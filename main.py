"""
main.py
=======

Interface de terminal do chatbot especialista em Python.

Responsável por:
  - Exibir a mensagem de boas-vindas e exemplos de perguntas.
  - Ler perguntas do usuário em um loop.
  - Encaminhar cada pergunta para a lógica do LangChain (chatbot.py).
  - Tratar erros da API da OpenAI (chave inválida, timeout, limite de uso).
  - Encerrar quando o usuário digitar "sair" ou "exit".
"""

import warnings
from langchain_core._api import LangChainDeprecationWarning

# Suprime avisos de deprecação internos do LangChain (ex: RunnableWithMessageHistory).
# Esses avisos são informativos para desenvolvedores da biblioteca e não afetam
# o funcionamento do chatbot.
warnings.filterwarnings("ignore", category=LangChainDeprecationWarning)

# python-dotenv carrega variáveis de um arquivo .env (se existir) para o
# ambiente, permitindo definir OPENAI_API_KEY localmente sem expor a chave.
from dotenv import load_dotenv

load_dotenv()

# Exceções específicas da OpenAI, usadas para dar mensagens de erro amigáveis.
from openai import (
    AuthenticationError,
    RateLimitError,
    APITimeoutError,
    APIConnectionError,
    APIError,
)

from chatbot import criar_chatbot, responder


# Comandos que encerram a conversa.
COMANDOS_DE_SAIDA = {"sair", "exit"}

# Exemplos exibidos ao iniciar, para orientar o usuário.
EXEMPLOS_DE_PERGUNTAS = [
    "Como criar uma lista em Python?",
    "Qual a diferença entre lista e tupla?",
    "Como funciona um decorator?",
]


def exibir_boas_vindas() -> None:
    """Mostra o cabeçalho e exemplos de perguntas no início do programa."""
    print("=" * 60)
    print("  Chatbot Especialista em Python")
    print("=" * 60)
    print("Tire suas dúvidas de programação Python. Eu mantenho o")
    print("contexto da conversa enquanto a sessão estiver aberta.\n")
    print("Exemplos de perguntas que você pode fazer:")
    for exemplo in EXEMPLOS_DE_PERGUNTAS:
        print(f"  - {exemplo}")
    print('\nDigite "sair" ou "exit" para encerrar a conversa.')
    print("=" * 60)


def main() -> None:
    # ---------------------------------------------------------------------
    # Cria o chatbot. Se a chave não estiver configurada, mostramos uma
    # mensagem clara e encerramos sem stack trace assustador.
    # ---------------------------------------------------------------------
    try:
        chatbot = criar_chatbot()
    except ValueError as erro:
        print(f"[Erro de configuração] {erro}")
        return

    exibir_boas_vindas()

    # ---------------------------------------------------------------------
    # Loop principal de conversa.
    # ---------------------------------------------------------------------
    while True:
        try:
            pergunta = input("\nVocê: ").strip()
        except (KeyboardInterrupt, EOFError):
            # Ctrl+C ou Ctrl+D encerram de forma limpa.
            print("\nAté logo!")
            break

        # Ignora linhas vazias.
        if not pergunta:
            continue

        # Comando de saída.
        if pergunta.lower() in COMANDOS_DE_SAIDA:
            print("Até logo! Bons estudos com Python.")
            break

        # -----------------------------------------------------------------
        # Envia a pergunta ao modelo e trata os possíveis erros da API.
        # -----------------------------------------------------------------
        try:
            resposta = responder(chatbot, pergunta)
            print(f"\nAssistente: {resposta}")

        except AuthenticationError:
            # Chave de API ausente ou inválida.
            print(
                "\n[Erro de autenticação] A chave da OpenAI é inválida ou expirou. "
                "Verifique a variável de ambiente OPENAI_API_KEY."
            )
        except RateLimitError:
            # Estouro de cota ou muitas requisições em pouco tempo.
            print(
                "\n[Limite de requisições] Você atingiu o limite de uso da API "
                "ou a cota acabou. Aguarde alguns instantes e tente novamente."
            )
        except (APITimeoutError, APIConnectionError):
            # Timeout ou falha de rede ao falar com a API.
            print(
                "\n[Falha de conexão] Não foi possível falar com a API da OpenAI "
                "(timeout ou problema de rede). Tente novamente em instantes."
            )
        except APIError as erro:
            # Outros erros retornados pela API da OpenAI.
            print(f"\n[Erro da API da OpenAI] {erro}")
        except Exception as erro:  # noqa: BLE001 - rede de segurança final
            # Qualquer erro inesperado: evita que o programa quebre.
            print(f"\n[Erro inesperado] {erro}")


if __name__ == "__main__":
    main()
