import { useState, useRef, useEffect, KeyboardEvent, useMemo } from "react";
import { Send, CornerDownLeft, TerminalSquare } from "lucide-react";
import { useSendMessage } from "@workspace/api-client-react";
import { ChatMessage, type ChatMessageData } from "@/components/chat/message";
import { TypingIndicator } from "@/components/chat/typing-indicator";
import { Button } from "@/components/ui/button";
import { Textarea } from "@/components/ui/textarea";

export default function Chat() {
  const [messages, setMessages] = useState<ChatMessageData[]>([]);
  const [input, setInput] = useState("");
  const sessionId = useMemo(() => crypto.randomUUID(), []);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  
  const sendMessage = useSendMessage();

  useEffect(() => {
    // Welcome message on first load
    const welcomeMessage: ChatMessageData = {
      id: crypto.randomUUID(),
      role: "assistant",
      content: "Olá! Sou seu assistente especialista em Python. Pergunte qualquer coisa sobre Python!",
      createdAt: new Date(),
    };
    setMessages([welcomeMessage]);
  }, []);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages, sendMessage.isPending]);

  const handleSend = () => {
    const trimmedInput = input.trim();
    if (!trimmedInput || sendMessage.isPending) return;

    const userMessageId = crypto.randomUUID();
    const newUserMsg: ChatMessageData = {
      id: userMessageId,
      role: "user",
      content: trimmedInput,
      createdAt: new Date(),
    };

    setMessages((prev) => [...prev, newUserMsg]);
    setInput("");

    sendMessage.mutate(
      { data: { pergunta: trimmedInput, session_id: sessionId } },
      {
        onSuccess: (data) => {
          const newAssistantMsg: ChatMessageData = {
            id: crypto.randomUUID(),
            role: "assistant",
            content: data.resposta,
            createdAt: new Date(),
          };
          setMessages((prev) => [...prev, newAssistantMsg]);
        },
        onError: (error: any) => {
          const errorMsg = error?.response?.data?.error || error?.message || "Ocorreu um erro ao processar sua mensagem.";
          const newSystemMsg: ChatMessageData = {
            id: crypto.randomUUID(),
            role: "system",
            content: errorMsg,
            createdAt: new Date(),
          };
          setMessages((prev) => [...prev, newSystemMsg]);
        }
      }
    );
  };

  const handleKeyDown = (e: KeyboardEvent<HTMLTextAreaElement>) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  return (
    <div className="flex flex-col h-[100dvh] bg-background">
      {/* Header */}
      <header className="h-14 border-b bg-card/50 backdrop-blur-md sticky top-0 z-10 flex items-center px-6 shrink-0">
        <div className="flex items-center gap-2">
          <div className="h-8 w-8 bg-accent/20 rounded-md flex items-center justify-center text-accent border border-accent/20">
            <TerminalSquare className="h-4 w-4" />
          </div>
          <div>
            <h1 className="font-semibold text-sm font-mono text-foreground tracking-tight">Python_Assistant</h1>
            <p className="text-[10px] text-muted-foreground font-mono opacity-80">v1.0.0 • Online</p>
          </div>
        </div>
      </header>

      {/* Messages Area */}
      <div className="flex-1 overflow-y-auto p-4 md:p-6 scroll-smooth">
        <div className="max-w-4xl mx-auto flex flex-col">
          {messages.map((msg) => (
            <ChatMessage key={msg.id} message={msg} />
          ))}
          {sendMessage.isPending && <TypingIndicator />}
          <div ref={messagesEndRef} className="h-4" />
        </div>
      </div>

      {/* Input Area */}
      <div className="p-4 bg-background border-t">
        <div className="max-w-4xl mx-auto relative flex items-end gap-2 bg-card rounded-xl border p-2 shadow-sm focus-within:ring-1 focus-within:ring-ring transition-all">
          <Textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Digite sua dúvida sobre Python..."
            className="min-h-[44px] max-h-[200px] resize-none border-0 shadow-none focus-visible:ring-0 py-3 px-3 bg-transparent text-sm sm:text-base scrollbar-thin font-sans"
            rows={1}
            data-testid="input-message"
          />
          <div className="flex flex-col gap-2 p-1">
            <Button
              size="icon"
              className="h-10 w-10 shrink-0 rounded-lg bg-accent hover:bg-accent/90 text-accent-foreground shadow-sm transition-transform active:scale-95 disabled:opacity-50"
              disabled={!input.trim() || sendMessage.isPending}
              onClick={handleSend}
              data-testid="button-send"
            >
              <Send className="h-4 w-4 ml-0.5" />
            </Button>
          </div>
          <div className="absolute -bottom-6 right-2 text-[10px] text-muted-foreground font-mono flex items-center gap-1 opacity-50">
            <kbd className="font-sans border border-border/50 rounded px-1 text-[9px] bg-muted/50"><CornerDownLeft className="inline w-2.5 h-2.5 mr-0.5"/>Enter</kbd> para enviar, <kbd className="font-sans border border-border/50 rounded px-1 text-[9px] bg-muted/50">Shift</kbd> + <kbd className="font-sans border border-border/50 rounded px-1 text-[9px] bg-muted/50"><CornerDownLeft className="inline w-2.5 h-2.5 mr-0.5"/>Enter</kbd> para pular linha
          </div>
        </div>
      </div>
    </div>
  );
}