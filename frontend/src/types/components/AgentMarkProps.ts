import type { ReactNode } from "react";

export type AgentMarkProps = {
  children: ReactNode;
  look?: "normal" | "filled" | "pulsing";
};
