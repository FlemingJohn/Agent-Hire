import styles from "@/styles/shared/AgentMark.module.css";
import type { AgentMarkProps } from "@/types/components/AgentMarkProps";

export function AgentMark({ children, look = "normal" }: AgentMarkProps) {
  return <span className={look === "normal" ? styles.mark : styles[look]}>{children}</span>;
}
