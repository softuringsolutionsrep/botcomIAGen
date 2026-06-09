# 🐍 Python Assistant — Chatbot Especialista em Python com IA

Um chatbot alimentado por **GPT-4** que responde dúvidas de programação Python em português. Funciona de dois modos: diretamente no terminal ou via interface web. Construído com **LangChain** + **OpenAI**, mantém o contexto da conversa — ou seja, o assistente se lembra do que foi dito antes e consegue responder perguntas de acompanhamento.

---

## 🎯 O que este projeto faz

Imagine ter um tutor de Python disponível 24h por dia, que:

- Explica conceitos de Python de forma clara e didática
- Dá exemplos de código funcionais junto com cada explicação
- Aponta boas práticas e erros comuns
- **Lembra o contexto da conversa** — você pode perguntar "como eu usaria isso no exemplo anterior?" e ele entende
- Está disponível tanto no terminal quanto numa interface web com visual moderno

**Exemplo de conversa:**
```
Você: Como funciona um decorator em Python?
Assistente: [explica decorators com exemplo de código]

Você: E como eu usaria isso para medir o tempo de execução?
Assistente: [continua com base no contexto da resposta anterior]
```

---

## 📁 Estrutura de Arquivos

```
📦 Raiz do projeto
├── chatbot.py           # 🧠 Cérebro do chatbot: configuração do LangChain e da IA
├── chatbot_server.py    # 🌐 Servidor web (Flask) que expõe o chatbot como API REST
├── main.py              # 💻 Interface de terminal: loop de perguntas e respostas
├── requirements.txt     # 📋 Lista de dependências Python necessárias
├── .env.example         # 🔑 Modelo do arquivo de configuração (sem chaves reais)
│
└── artifacts/
    ├── api-server/      # ⚙️  Servidor Node.js que conecta o frontend ao chatbot
    └── chatbot-web/     # 🖥️  Interface web (React) — o "chat visual"
```

### O que cada arquivo principal faz

| Arquivo | Função |
|---|---|
| `chatbot.py` | Configura todos os componentes do LangChain: o modelo de IA, o prompt de sistema, a memória da conversa e a cadeia de processamento |
| `chatbot_server.py` | Transforma o chatbot num serviço web acessível via HTTP — necessário para a interface web funcionar |
| `main.py` | Interface de linha de comando: você digita, ele responde no terminal |

---

## 🏗️ Como funciona por dentro

```
┌─────────────┐       ┌──────────────────┐       ┌────────────────┐
│  Você digita │──────▶│  LangChain       │──────▶│  OpenAI GPT-4  │
│  uma pergunta│       │  (orquestrador)  │       │  (a IA de fato)│
└─────────────┘       │                  │◀──────└────────────────┘
                       │  • Prompt sistema│
                       │  • Histórico     │
                       │  • Formatação    │
                       └──────────────────┘
```

**LangChain** é a "cola" que une tudo: ele pega sua pergunta, adiciona o histórico da conversa, aplica o prompt de sistema ("você é especialista em Python"), e envia tudo formatado para o GPT-4. A resposta volta, é salva no histórico e exibida para você.

---

## 🚀 Como usar

### Pré-requisitos

- Python 3.11 ou superior
- Uma chave de API da OpenAI ([obter aqui](https://platform.openai.com/api-keys))
  - Contas novas recebem créditos gratuitos para começar

### 1. Configure a chave da API

Crie um arquivo `.env` na raiz do projeto (copie o `.env.example`):

```bash
cp .env.example .env
```

Abra o `.env` e preencha:

```
OPENAI_API_KEY=sk-sua-chave-aqui
```

> ⚠️ **Nunca faça commit do arquivo `.env`** — ele já está no `.gitignore` por segurança.

### 2. Instale as dependências

```bash
pip install -r requirements.txt
```

### 3. Modo terminal (mais simples)

```bash
python main.py
```

```
============================================================
  Chatbot Especialista em Python
============================================================
Tire suas dúvidas de programação Python. Eu mantenho o
contexto da conversa enquanto a sessão estiver aberta.

Exemplos de perguntas que você pode fazer:
  - Como criar uma lista em Python?
  - Qual a diferença entre lista e tupla?
  - Como funciona um decorator?

Digite "sair" ou "exit" para encerrar a conversa.
============================================================

Você: ▊
```

### 4. Modo web (interface visual)

Inicie o servidor Flask:

```bash
python chatbot_server.py
```

A API estará disponível em `http://localhost:8000/chat`. No ambiente Replit, a interface web completa é iniciada automaticamente junto com o botão **Run**.

---

## 🔌 API REST

O `chatbot_server.py` expõe um endpoint simples para integração com qualquer sistema:

**`POST /chat`**

```json
// Requisição
{
  "pergunta": "Como criar uma lista em Python?",
  "session_id": "usuario-123"
}

// Resposta
{
  "resposta": "Para criar uma lista em Python, você pode usar colchetes []..."
}
```

O `session_id` garante que conversas de usuários diferentes não se misturam. Cada ID tem seu próprio histórico independente.

---

## 💡 Exemplos de Projetos que Podem Usar Este Código

Esta estrutura é um ponto de partida para vários tipos de projeto. Veja como adaptar:

---

### 📚 1. Tutor de Matérias Escolares

**O que mudar:** o `SYSTEM_PROMPT` em `chatbot.py`

```python
SYSTEM_PROMPT = """
Você é um tutor de Matemática para alunos do ensino médio.
Explique de forma simples, usando exemplos do dia a dia.
Quando o aluno errar, corrija com paciência e incentive.
"""
```

**Casos de uso:** plataformas de reforço escolar, aplicativos de estudo, chatbots de dúvidas de cursos online.

---

### 🏢 2. Assistente de Atendimento ao Cliente

**O que mudar:** o prompt + adicionar contexto do negócio

```python
SYSTEM_PROMPT = """
Você é o assistente virtual da Loja XYZ.
Responda apenas dúvidas sobre nossos produtos, pedidos e devoluções.
Nosso horário de atendimento humano é das 9h às 18h.
Para falar com um atendente, o cliente deve ligar para 0800-000-0000.
"""
```

**Casos de uso:** e-commerce, clínicas, imobiliárias, qualquer negócio com perguntas repetitivas de clientes.

---

### 👩‍💻 3. Assistente de Documentação de Código

**O que mudar:** o prompt + integrar com arquivos do projeto

```python
SYSTEM_PROMPT = """
Você é um assistente especialista na base de código desta empresa.
Abaixo está a documentação dos principais módulos:
[DOCUMENTAÇÃO AQUI]
Responda dúvidas técnicas da equipe com base nesta documentação.
"""
```

**Casos de uso:** ferramentas internas de dev, wikis interativas, onboarding de novos programadores.

---

### 🍽️ 4. Assistente de Receitas e Culinária

**O que mudar:** apenas o prompt

```python
SYSTEM_PROMPT = """
Você é um chef especialista em culinária brasileira.
Sugira receitas com base nos ingredientes que o usuário tem em casa.
Sempre pergunte sobre restrições alimentares antes de sugerir.
"""
```

**Casos de uso:** aplicativos de culinária, assistentes para reduzir desperdício de alimentos.

---

### 🏥 5. Triagem Inicial de Saúde (não substituindo médico)

**O que mudar:** o prompt com disclaimers adequados

```python
SYSTEM_PROMPT = """
Você é um assistente de saúde informativo.
IMPORTANTE: Você NÃO é médico e não faz diagnósticos.
Seu papel é orientar o usuário a buscar atendimento adequado
e fornecer informações gerais sobre sintomas comuns.
Sempre recomende consultar um profissional de saúde.
"""
```

---

## 🛠️ Personalizações Comuns

### Trocar o modelo de IA

Em `chatbot.py`, na criação do `ChatOpenAI`:

```python
# GPT-4 (padrão — mais inteligente, mais caro)
llm = ChatOpenAI(model="gpt-4", ...)

# GPT-4o-mini (mais rápido e econômico para projetos em produção)
llm = ChatOpenAI(model="gpt-4o-mini", ...)
```

### Ajustar o "tom" das respostas

O parâmetro `temperature` controla a criatividade:

```python
temperature=0.0  # Respostas mais precisas e consistentes (ideal para código)
temperature=0.7  # Respostas mais criativas e variadas (ideal para escrita)
temperature=1.0  # Máxima criatividade
```

### Limitar o histórico de conversa

Para economizar tokens em produção, limite quantas mensagens anteriores são enviadas ao modelo. Isso pode ser feito armazenando apenas as últimas N mensagens no histórico.

---

## 📦 Dependências

| Pacote | Versão | Para que serve |
|---|---|---|
| `langchain` | 1.3.4 | Orquestração do fluxo de IA |
| `langchain-core` | 1.4.2 | Componentes base do LangChain |
| `langchain-openai` | 1.2.2 | Integração com a API da OpenAI |
| `openai` | 2.41.0 | SDK oficial da OpenAI |
| `python-dotenv` | 1.2.2 | Leitura de variáveis do arquivo `.env` |
| `flask` *(server)* | — | Servidor web para a interface visual |
| `flask-cors` *(server)* | — | Permite requisições do frontend |

---

## 🔒 Segurança

- A chave da API **nunca** aparece no código — ela é lida exclusivamente da variável de ambiente `OPENAI_API_KEY`
- O arquivo `.env` está no `.gitignore` e nunca é enviado ao repositório
- Use `.env.example` (sem valores reais) como referência para outros desenvolvedores do time

---

## 📄 Licença

MIT — use, modifique e distribua livremente.
