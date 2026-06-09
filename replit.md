# Python Chatbot — Assistente Especialista em Python

Um chatbot especialista em programação Python com interface web, construído com LangChain + GPT-4 no backend e React no frontend.

## Run & Operate

- `pnpm --filter @workspace/chatbot-web run dev` — frontend React (porta dinâmica, path `/`)
- `pnpm --filter @workspace/api-server run dev` — API Express (porta 8080, path `/api`)
- `uv run python chatbot_server.py` — servidor Flask do chatbot (porta 8000)
- `python main.py` — interface de terminal do chatbot
- `pnpm run typecheck` — typecheck completo de todos os pacotes
- `pnpm run build` — typecheck + build de todos os pacotes
- `pnpm --filter @workspace/api-spec run codegen` — regenerar hooks React Query e schemas Zod a partir do OpenAPI
- Required env: `OPENAI_API_KEY` — chave da API OpenAI

## Stack

- pnpm workspaces, Node.js 24, TypeScript 5.9
- Frontend: React 18 + Vite + Tailwind CSS + shadcn/ui
- API: Express 5 (proxy entre frontend e chatbot Python)
- Chatbot: Python + LangChain + OpenAI GPT-4 + Flask
- Markdown rendering: react-markdown + remark-gfm
- Syntax highlighting: react-syntax-highlighter (Prism, tema dark)
- Validação: Zod (`zod/v4`), API codegen via Orval (OpenAPI spec)

## Where things live

- `chatbot.py` — lógica LangChain (model, prompt, memória em sessão)
- `chatbot_server.py` — servidor Flask que expõe `/chat` como REST API
- `main.py` — interface de terminal (loop de leitura)
- `artifacts/chatbot-web/` — frontend React da interface web
- `artifacts/api-server/` — API Express (proxy `/api/chat` → Flask)
- `lib/api-spec/openapi.yaml` — contrato OpenAPI (source of truth)
- `lib/api-client-react/` — hooks React Query gerados por Orval
- `lib/api-zod/` — schemas Zod gerados por Orval

## Architecture decisions

- O servidor Flask (`chatbot_server.py`) mantém a instância do chatbot em memória, preservando o histórico de conversa por `session_id` ao longo da sessão do servidor.
- O Express apenas faz proxy da chamada `/api/chat` para `localhost:8000/chat`, mantendo os dois backends separados.
- O frontend gera um `session_id` com `crypto.randomUUID()` no mount para isolar cada aba/usuário.
- O LangChain usa `InMemoryChatMessageHistory` — o histórico é perdido ao reiniciar o servidor Flask.

## Product

- Interface web completa: campo de input, botão enviar, área de chat com scroll automático
- Mensagens do usuário (direita) e do assistente (esquerda) com visual distinto
- Blocos de código Python com syntax highlighting (Prism, dark theme)
- Markdown completo nas respostas (negrito, itálico, listas, tabelas)
- Indicador de "digitando..." enquanto aguarda resposta
- Enter para enviar, Shift+Enter para nova linha
- Histórico de conversa preservado durante a sessão

## User preferences

_Populate as you build — explicit user instructions worth remembering across sessions._

## Gotchas

- O servidor Flask usa `InMemoryChatMessageHistory` — reiniciar o servidor apaga o histórico.
- A chave `OPENAI_API_KEY` deve estar configurada como variável de ambiente antes de rodar o chatbot.
- Ao mudar o spec OpenAPI, sempre rodar `pnpm --filter @workspace/api-spec run codegen` antes de usar os tipos atualizados.

## Pointers

- See the `pnpm-workspace` skill for workspace structure, TypeScript setup, and package details
