import React from "react";
import { AgentBot } from "@/shared/components/agentBot/AgentBot";
import styles from "./DiagramNode.module.css";

export const BotFigure: React.FC = () => {
  return (
    <svg className={styles.figure} viewBox="0 0 84 84">
      <AgentBot x={42} y={42} scale={0.38} tone="solid" isMasked={false} />
    </svg>
  );
};
