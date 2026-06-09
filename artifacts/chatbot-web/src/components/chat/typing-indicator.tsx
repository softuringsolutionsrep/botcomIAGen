import { type FC } from "react";
import { Terminal } from "lucide-react";

export const TypingIndicator: FC = () => {
  return (
    <div className="flex w-full my-6 gap-4 animate-in fade-in duration-300">
      <div className="flex items-center justify-center h-10 w-10 shrink-0 rounded-full border shadow-sm bg-accent/20 border-accent/30 text-accent">
        <Terminal className="h-5 w-5" />
      </div>
      
      <div className="flex items-start">
        <div className="px-5 py-4 rounded-2xl bg-card border border-border rounded-tl-sm shadow-sm flex items-center h-[52px]">
          <div className="flex space-x-1.5 items-center">
            <div className="w-2 h-2 bg-muted-foreground/50 rounded-full animate-bounce [animation-delay:-0.3s]" />
            <div className="w-2 h-2 bg-muted-foreground/50 rounded-full animate-bounce [animation-delay:-0.15s]" />
            <div className="w-2 h-2 bg-muted-foreground/50 rounded-full animate-bounce" />
          </div>
        </div>
      </div>
    </div>
  );
};
