import React from "react";
import { useCurrentFrame } from "remotion";
import { pathLength, pointAlongPath } from "../../pathLength";
import type { DiagramEdgesProps } from "./DiagramEdges.interface";
import styles from "./DiagramEdges.module.css";
import { EdgeLine } from "./EdgeLine";

const PULSE_START_FRAME = 120;
const PULSE_LOOP_FRAMES = 90;

export const DiagramEdges: React.FC<DiagramEdgesProps> = ({ edges, pulsePath }) => {
  const frame = useCurrentFrame();

  const lines: React.ReactNode[] = [];
  for (let index = 0; index < edges.length; index += 1) {
    lines.push(<EdgeLine key={`edge-${index}`} edge={edges[index]} />);
  }

  let pulse: React.ReactNode = null;
  if (frame >= PULSE_START_FRAME) {
    const loopFrame = (frame - PULSE_START_FRAME) % PULSE_LOOP_FRAMES;
    const point = pointAlongPath(pulsePath, (loopFrame / PULSE_LOOP_FRAMES) * pathLength(pulsePath));
    pulse = (
      <g>
        <circle cx={point.x} cy={point.y} r={16} fill="#191919" opacity={0.15} />
        <circle cx={point.x} cy={point.y} r={8} fill="#191919" />
      </g>
    );
  }

  return (
    <svg className={styles.layer} viewBox="0 0 1920 1080">
      {lines}
      {pulse}
    </svg>
  );
};
