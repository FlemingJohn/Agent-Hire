import React from "react";
import { CIRCLE_SIZE, PANEL_GAP, PANEL_TOP, STATION_TOP, panelLeft, panelWidth, stationCenterX } from "../../stationLayout";
import type { StepRailProps } from "./StepRail.interface";
import styles from "./StepRail.module.css";

export const StepRail: React.FC<StepRailProps> = ({
  frame,
  stepCount,
  tokenX,
  hasStarted,
  isFlowFinished,
  panelCount,
}) => {
  const lineY = STATION_TOP + CIRCLE_SIZE / 2;
  const firstX = stationCenterX(0, stepCount);
  const lastX = stationCenterX(stepCount - 1, stepCount);
  const pulse = 14 + 6 * Math.abs(Math.sin(frame / 6));

  const arrows: React.ReactNode[] = [];
  for (let index = 0; index < panelCount - 1; index += 1) {
    const startX = panelLeft(index, panelCount) + panelWidth(panelCount) + 10;
    const endX = startX + PANEL_GAP - 20;
    const arrowY = PANEL_TOP + 46;
    arrows.push(
      <g key={`arrow-${index}`}>
        <line x1={startX} y1={arrowY} x2={endX} y2={arrowY} stroke="#191919" strokeWidth={3} />
        <polyline points={`${endX - 8},${arrowY - 7} ${endX},${arrowY} ${endX - 8},${arrowY + 7}`} fill="none" stroke="#191919" strokeWidth={3} />
      </g>,
    );
  }

  return (
    <svg className={styles.rail} viewBox="0 0 1920 1080">
      <line x1={firstX} y1={lineY} x2={lastX} y2={lineY} stroke="#d3d2ce" strokeWidth={3} strokeDasharray="10 10" />
      <line x1={firstX} y1={lineY} x2={tokenX} y2={lineY} stroke="#191919" strokeWidth={4} opacity={hasStarted ? 1 : 0} />
      <g opacity={hasStarted && !isFlowFinished ? 1 : 0}>
        <circle cx={tokenX} cy={lineY} r={pulse} fill="#191919" opacity={0.15} />
        <circle cx={tokenX} cy={lineY} r={9} fill="#191919" />
      </g>
      {arrows}
    </svg>
  );
};
