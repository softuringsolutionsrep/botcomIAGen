import { type FC, memo } from "react";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { Prism as SyntaxHighlighter } from "react-syntax-highlighter";
import { vscDarkPlus } from "react-syntax-highlighter/dist/esm/styles/prism";
import { cn } from "@/lib/utils";
import { Terminal, User } from "lucide-react";

export type MessageRole = "user" | "assistant" | "system";

export interface ChatMessageData {
  id: string;
  role: MessageRole;
  content: string;
  createdAt: Date;
}

interface ChatMessageProps {
  message: ChatMessageData;
}

export const ChatMessage: FC<ChatMessageProps> = memo(({ message }) => {
  const isUser = message.role === "user";
  const isSystem = message.role === "system";

  if (isSystem) {
    return (
      <div className="flex justify-center my-4 animate-in fade-in slide-in-from-bottom-2 duration-300">
        <div className="bg-destructive/10 text-destructive text-sm px-4 py-2 rounded-md max-w-[80%] text-center border border-destructive/20" data-testid={`msg-system-${message.id}`}>
          {message.content}
        </div>
      </div>
    );
  }

  return (
    <div
      className={cn(
        "flex w-full my-6 gap-4 animate-in fade-in slide-in-from-bottom-4 duration-500",
        isUser ? "flex-row-reverse" : "flex-row"
      )}
      data-testid={`msg-${message.role}-${message.id}`}
    >
      <div className={cn(
        "flex items-center justify-center h-10 w-10 shrink-0 rounded-full border shadow-sm",
        isUser 
          ? "bg-primary/20 border-primary/30 text-primary" 
          : "bg-accent/20 border-accent/30 text-accent"
      )}>
        {isUser ? <User className="h-5 w-5" /> : <Terminal className="h-5 w-5" />}
      </div>
      
      <div
        className={cn(
          "flex flex-col max-w-[85%] sm:max-w-[75%]",
          isUser ? "items-end" : "items-start"
        )}
      >
        <div
          className={cn(
            "px-5 py-4 rounded-2xl text-sm md:text-base shadow-sm border",
            isUser
              ? "bg-primary text-primary-foreground border-primary rounded-tr-sm"
              : "bg-card text-card-foreground border-border rounded-tl-sm"
          )}
        >
          {isUser ? (
            <div className="whitespace-pre-wrap">{message.content}</div>
          ) : (
            <ReactMarkdown
              className="prose prose-sm md:prose-base dark:prose-invert prose-p:leading-relaxed prose-pre:p-0 prose-pre:my-2 prose-pre:bg-transparent prose-code:text-accent max-w-none"
              remarkPlugins={[remarkGfm]}
              components={{
                code({ node, inline, className, children, ...props }: any) {
                  const match = /language-(\w+)/.exec(className || "");
                  return !inline && match ? (
                    <div className="rounded-md overflow-hidden border border-border/50 my-3">
                      <div className="bg-muted px-3 py-1.5 text-xs text-muted-foreground font-mono flex items-center border-b border-border/50">
                        {match[1]}
                      </div>
                      <SyntaxHighlighter
                        {...props}
                        style={vscDarkPlus}
                        language={match[1]}
                        PreTag="div"
                        customStyle={{
                          margin: 0,
                          padding: '1rem',
                          background: 'transparent',
                          fontSize: '0.875rem'
                        }}
                      >
                        {String(children).replace(/\n$/, "")}
                      </SyntaxHighlighter>
                    </div>
                  ) : (
                    <code {...props} className={cn("font-mono font-medium", className)}>
                      {children}
                    </code>
                  );
                },
              }}
            >
              {message.content}
            </ReactMarkdown>
          )}
        </div>
        <span className="text-[10px] text-muted-foreground mt-1.5 px-1 font-mono opacity-50">
          {message.createdAt.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
        </span>
      </div>
    </div>
  );
});
