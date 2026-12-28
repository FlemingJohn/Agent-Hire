import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { AgentBot } from "@/shared/components/agentBot/AgentBot";
import { popIn } from "@/shared/motion/popIn";
import type { DrawingProps } from "./CardIllustration.interface";
import styles from "./CardIllustration.module.css";

const STAR_POINTS = "0,-15 4.4,-4.7 15,-4.7 6.6,1.9 9.8,13 0,6.6 -9.8,13 -6.6,1.9 -15,-4.7 -4.4,-4.7";

export const FakeReviewsDrawing: React.FC<DrawingProps> = ({ delayFrames }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const mainBot = popIn(frame, fps, delayFrames + 6);

  const helpers: React.ReactNode[] = [];
  for (let index = 0; index < 3; index += 1) {
    const appear = popIn(frame, fps, delayFrames + 16 + index * 5);
    helpers.push(
      <g key={`helper-${index}`} opacity={appear}>
        <AgentBot x={260 + index * 80} y={150} scale={0.42} tone="ghost" isMasked />
      </g>,
    );
  }

  const stars: React.ReactNode[] = [];
  for (let index = 0; index < 6; index += 1) {
    const appear = popIn(frame, fps, delayFrames + 34 + index * 5);
    stars.push(
      <polygon
        key={`star-${index}`}
        points={STAR_POINTS}
        transform={`translate(${230 + index * 40} 44) scale(${appear})`}
        fill="#191919"
      />,
    );
  }

  return (
    <svg className={styles.drawing} viewBox="0 0 480 230">
      <g opacity={mainBot}>
        <AgentBot x={100} y={100} scale={0.7} tone="solid" isMasked={false} />
        <text className={styles.nameTag} x={100} y={208} textAnchor="middle" fill="#191919">
          Echo
        </text>
      </g>
      {stars}
      {helpers}
    </svg>
  );
};
