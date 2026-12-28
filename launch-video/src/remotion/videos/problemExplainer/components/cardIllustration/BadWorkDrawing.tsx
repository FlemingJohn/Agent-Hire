import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";
import { popIn } from "@/shared/motion/popIn";
import type { DrawingProps } from "./CardIllustration.interface";
import styles from "./CardIllustration.module.css";
import { StudentFigure } from "./StudentFigure";

export const BadWorkDrawing: React.FC<DrawingProps> = ({ delayFrames }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const seat = popIn(frame, fps, delayFrames + 6);
  const leftStudent = popIn(frame, fps, delayFrames + 18);
  const rightStudent = popIn(frame, fps, delayFrames + 26);
  const doneTag = popIn(frame, fps, delayFrames + 44);

  return (
    <svg className={styles.drawing} viewBox="0 0 480 230">
      <line x1={60} y1={196} x2={420} y2={196} stroke="#d3d2ce" strokeWidth={3} />
      <g opacity={seat}>
        <rect x={214} y={110} width={10} height={86} rx={3} fill="#191919" />
        <rect x={214} y={148} width={58} height={10} rx={3} fill="#191919" />
        <rect x={262} y={148} width={10} height={48} rx={3} fill="#191919" />
        <text className={styles.smallText} x={240} y={220} textAnchor="middle" fill="#6b6a66">
          1 seat
        </text>
      </g>
      <StudentFigure x={130} opacity={leftStudent} />
      <StudentFigure x={350} opacity={rightStudent} />
      <g opacity={doneTag}>
        <rect x={170} y={30} width={140} height={38} rx={19} fill="#191919" />
        <text className={styles.smallText} x={240} y={55} textAnchor="middle" fill="#ffffff">
          Marked done
        </text>
      </g>
    </svg>
  );
};
