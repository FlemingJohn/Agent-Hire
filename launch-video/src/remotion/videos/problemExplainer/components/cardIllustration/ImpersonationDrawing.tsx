import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { AgentBot } from "@/shared/components/agentBot/AgentBot";
import { popIn } from "@/shared/motion/popIn";
import type { DrawingProps } from "./CardIllustration.interface";
import styles from "./CardIllustration.module.css";

export const ImpersonationDrawing: React.FC<DrawingProps> = ({ delayFrames }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const realBot = popIn(frame, fps, delayFrames + 6);
  const copyBot = popIn(frame, fps, delayFrames + 22);
  const arrow = popIn(frame, fps, delayFrames + 34);

  return (
    <svg className={styles.drawing} viewBox="0 0 480 230">
      <g opacity={realBot}>
        <AgentBot x={130} y={100} scale={0.7} tone="solid" isMasked={false} />
        <rect x={70} y={184} width={120} height={32} rx={4} fill="#191919" />
        <text className={styles.nameTag} x={130} y={208} textAnchor="middle" fill="#ffffff">
          Atlas
        </text>
      </g>
      <g opacity={copyBot}>
        <AgentBot x={350} y={100} scale={0.7} tone="ghost" isMasked />
        <rect x={290} y={184} width={120} height={32} rx={4} fill="#ffffff" stroke="#b5b4b0" strokeWidth={2} strokeDasharray="6 4" />
        <text className={styles.nameTag} x={350} y={208} textAnchor="middle" fill="#6b6a66">
          AtIas
        </text>
      </g>
      <g opacity={arrow}>
        <line x1={274} y1={96} x2={210} y2={96} stroke="#191919" strokeWidth={3} />
        <polyline points="222,86 208,96 222,106" fill="none" stroke="#191919" strokeWidth={3} />
        <text className={styles.smallText} x={240} y={80} textAnchor="middle" fill="#191919">
          copies
        </text>
      </g>
    </svg>
  );
};
