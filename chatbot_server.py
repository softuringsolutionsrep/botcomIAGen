"""
chatbot_server.py
=================

Servidor HTTP leve (WSGI/Flask) que expõe o chatbot do LangChain como uma API REST.

Endpoint:
  POST /chat
    Body JSON: { "pergunta": "<texto>", "session_id": "<id>" }
    Response:  { "resposta": "<texto>" }
              ou { "error": "<mensagem>" }  com status 4xx/5xx
"""

import warnings
from langchain_core._api import LangChainDeprecationWarning

warnings.filterwarnings("ignore", category=LangChainDeprecationWarning)

import os
import sys
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

from openai import (
    AuthenticationError,
    RateLimitError,
    APITimeoutError,
    APIConnectionError,
    APIError,
)

load_dotenv()

from chatbot import criar_chatbot, responder

app = Flask(__name__)
CORS(app)

_chatbot_instance = None


def get_chatbot():
    global _chatbot_instance
    if _chatbot_instance is None:
        _chatbot_instance = criar_chatbot()
    return _chatbot_instance


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True, silent=True)
    if not data or "pergunta" not in data:
        return jsonify({"error": "Campo 'pergunta' é obrigatório."}), 400

    pergunta = str(data["pergunta"]).strip()
    if not pergunta:
        return jsonify({"error": "A pergunta não pode estar vazia."}), 400

    session_id = str(data.get("session_id", "sessao-web")).strip() or "sessao-web"

    try:
        bot = get_chatbot()
        resposta_texto = responder(bot, pergunta, session_id=session_id)
        return jsonify({"resposta": resposta_texto})
    except AuthenticationError:
        return jsonify({"error": "Chave da OpenAI inválida ou expirada."}), 401
    except RateLimitError:
        return jsonify({"error": "Limite de uso da API atingido. Tente novamente em instantes."}), 429
    except (APITimeoutError, APIConnectionError):
        return jsonify({"error": "Timeout ou falha de rede ao falar com a API da OpenAI."}), 503
    except APIError as e:
        return jsonify({"error": f"Erro da API da OpenAI: {e}"}), 502
    except ValueError as e:
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": f"Erro inesperado: {e}"}), 500


@app.route("/healthz", methods=["GET"])
def healthz():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    port = int(os.environ.get("CHATBOT_PORT", 8000))
    app.run(host="0.0.0.0", port=port, debug=False)
