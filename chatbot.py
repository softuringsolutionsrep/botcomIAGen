"""
chatbot.py
==========

Lógica principal do chatbot especialista em programação Python.

Aqui configuramos todos os componentes do LangChain usados:
  - ChatOpenAI            -> conexão com o LLM (GPT-4) da OpenAI
  - ChatPromptTemplate    -> molde da conversa, incluindo o system prompt
  - MessagesPlaceholder   -> ponto onde o histórico da conversa é injetado
  - InMemoryChatMessageHistory -> memória de contexto (em memória, por sessão)
  - RunnableWithMessageHistory -> liga a "chain" à memória automaticamente
"""

import os

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.chat_history import InMemoryChatMessageHistory
from langchain_core.runnables.history import RunnableWithMessageHistory


# ---------------------------------------------------------------------------
# System prompt: define a "personalidade" e a especialidade do assistente.
# É a primeira instrução enviada ao modelo e vale para toda a conversa.
# ---------------------------------------------------------------------------
SYSTEM_PROMPT = (
    "Você é um assistente especialista em programação Python. "
    "Responda exclusivamente dúvidas relacionadas a Python (sintaxe, bibliotecas "
    "padrão e populares, boas práticas, estruturas de dados, orientação a objetos, "
    "decorators, geradores, async, testes, performance, etc.).\n\n"
    "Diretrizes ao responder:\n"
    "- Explique de forma clara e didática, em português.\n"
    "- Sempre que fizer sentido, inclua um exemplo de código curto e funcional.\n"
    "- Aponte boas práticas e erros comuns relacionados ao tema.\n"
    "- Se a pergunta não for sobre Python, explique gentilmente que você é "
    "especializado apenas em Python e convide o usuário a perguntar sobre o tema."
)


def criar_chatbot():
    """
    Monta e devolve o chatbot pronto para uso (com memória de contexto).

    Retorna um objeto "RunnableWithMessageHistory" que pode ser invocado com
    uma pergunta e mantém, automaticamente, o histórico da conversa.
    """

    # -----------------------------------------------------------------------
    # 1) Lê a chave da API a partir da variável de ambiente.
    #    A chave NUNCA fica escrita no código (boa prática de segurança).
    # -----------------------------------------------------------------------
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise ValueError(
            "A variável de ambiente OPENAI_API_KEY não está definida. "
            "Defina sua chave da OpenAI antes de executar o chatbot."
        )

    # -----------------------------------------------------------------------
    # 2) ChatOpenAI: o "modelo de linguagem" (LLM) em si.
    #    - model        -> usamos o GPT-4
    #    - temperature  -> 0.3 deixa as respostas mais focadas/consistentes
    #    - timeout      -> tempo máximo (s) de espera por resposta da API
    #    - max_retries  -> novas tentativas automáticas em falhas temporárias
    # -----------------------------------------------------------------------
    llm = ChatOpenAI(
        model="gpt-4",
        temperature=0.3,
        timeout=30,
        max_retries=2,
        api_key=api_key,
    )

    # -----------------------------------------------------------------------
    # 3) ChatPromptTemplate: o "molde" das mensagens enviadas ao modelo.
    #    - A mensagem "system" carrega o SYSTEM_PROMPT (a especialidade).
    #    - MessagesPlaceholder("history") é onde o histórico da conversa
    #      será inserido automaticamente a cada nova pergunta.
    #    - A mensagem "human" recebe a pergunta atual do usuário.
    # -----------------------------------------------------------------------
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_PROMPT),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{pergunta}"),
        ]
    )

    # -----------------------------------------------------------------------
    # 4) A "chain" (cadeia): o prompt alimenta o LLM.
    #    O operador "|" conecta os componentes do LangChain em sequência:
    #    pergunta -> prompt formatado -> modelo -> resposta.
    # -----------------------------------------------------------------------
    chain = prompt | llm

    # -----------------------------------------------------------------------
    # 5) Memória de contexto.
    #    InMemoryChatMessageHistory guarda as mensagens trocadas na sessão
    #    (apenas na memória do processo; some quando o programa encerra).
    #    Usamos um dicionário para isolar o histórico de cada session_id,
    #    garantindo que sessões diferentes não compartilhem contexto.
    # -----------------------------------------------------------------------
    _historicos: dict[str, InMemoryChatMessageHistory] = {}

    def obter_historico(session_id: str) -> InMemoryChatMessageHistory:
        # Devolve (ou cria) o histórico exclusivo da sessão informada.
        # Cada session_id recebe seu próprio objeto, sem cruzar contextos.
        if session_id not in _historicos:
            _historicos[session_id] = InMemoryChatMessageHistory()
        return _historicos[session_id]

    # -----------------------------------------------------------------------
    # 6) RunnableWithMessageHistory: embrulha a chain e a memória.
    #    - input_messages_key   -> nome da variável da pergunta no prompt
    #    - history_messages_key -> nome do MessagesPlaceholder do histórico
    #    A cada invoke, ele injeta o histórico no prompt e, depois, salva
    #    a nova pergunta + resposta no histórico automaticamente.
    # -----------------------------------------------------------------------
    chatbot = RunnableWithMessageHistory(
        chain,
        obter_historico,
        input_messages_key="pergunta",
        history_messages_key="history",
    )

    return chatbot


def responder(chatbot, pergunta: str, session_id: str = "sessao-terminal") -> str:
    """
    Envia uma pergunta ao chatbot e devolve apenas o texto da resposta.

    O parâmetro `session_id` identifica a conversa para a memória. Mantemos
    um valor fixo porque o terminal trabalha com uma única sessão.
    """
    resposta = chatbot.invoke(
        {"pergunta": pergunta},
        config={"configurable": {"session_id": session_id}},
    )
    # A resposta é um objeto de mensagem (AIMessage); .content é o texto.
    return resposta.content
