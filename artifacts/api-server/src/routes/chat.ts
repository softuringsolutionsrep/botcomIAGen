import { Router, type IRouter } from "express";
import { SendMessageBody, SendMessageResponse } from "@workspace/api-zod";

const router: IRouter = Router();

const CHATBOT_URL = process.env["CHATBOT_URL"] ?? "http://localhost:8000";

router.post("/chat", async (req, res) => {
  const parsed = SendMessageBody.safeParse(req.body);
  if (!parsed.success) {
    res.status(400).json({ error: "Campo 'pergunta' é obrigatório." });
    return;
  }

  try {
    const response = await fetch(`${CHATBOT_URL}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(parsed.data),
    });

    const data = await response.json();

    if (!response.ok) {
      res.status(response.status).json(data);
      return;
    }

    const validated = SendMessageResponse.parse(data);
    res.json(validated);
  } catch (err) {
    res.status(503).json({ error: "Não foi possível conectar ao servidor do chatbot." });
  }
});

export default router;
