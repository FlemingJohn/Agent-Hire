import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { pathLength, pointsAttribute } from "../../pathLength";
import type { EdgeLineProps } from "./DiagramEdges.interface";
import styles from "./DiagramEdges.module.css";

const DRAW_FRAMES = 18;

export const EdgeLine: React.FC<EdgeLineProps> = ({ edge }) => {
  const frame = useCurrentFrame();
  const progress = interpolate(frame, [edge.delayFrames, edge.delayFrames + DRAW_FRAMES], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const length = pathLength(edge.points);
  const last = edge.points[edge.points.length - 1];
  const before = edge.points[edge.points.length - 2];
  const deltaX = last.x - before.x;
  const deltaY = last.y - before.y;
  const size = Math.sqrt(deltaX * deltaX + deltaY * deltaY);
  const unitX = deltaX / size;
  const unitY = deltaY / size;
  const wingOne = `${last.x - unitX * 12 - unitY * 8},${last.y - unitY * 12 + unitX * 8}`;
  const wingTwo = `${last.x - unitX * 12 + unitY * 8},${last.y - unitY * 12 - unitX * 8}`;

  let line: React.ReactNode = (
    <polyline
      points={pointsAttribute(edge.points)}
      fill="none"
      stroke="#191919"
      strokeWidth={2.5}
      strokeLinejoin="round"
      strokeDasharray={length}
      strokeDashoffset={length * (1 - progress)}
    />
  );
  if (edge.isDashed) {
    line = (
      <polyline
        points={pointsAttribute(edge.points)}
        fill="none"
        stroke="#191919"
        strokeWidth={2.5}
        strokeLinejoin="round"
        strokeDasharray="12 10"
        strokeDashoffset={-frame * 1.2}
        opacity={progress}
      />
    );
  }

  let caption: React.ReactNode = null;
  if (edge.caption.length > 0) {
    caption = (
      <g opacity={progress}>
        <rect x={edge.captionX - 6} y={edge.captionY - 22} width={edge.caption.length * 10 + 12} height={32} fill="#ffffff" />
        <text className={styles.caption} x={edge.captionX} y={edge.captionY}>
          {edge.caption}
        </text>
      </g>
    );
  }

  return (
    <g>
      {line}
      <polyline
        points={`${wingOne} ${last.x},${last.y} ${wingTwo}`}
        fill="none"
        stroke="#191919"
        strokeWidth={2.5}
        strokeLinejoin="round"
        opacity={progress > 0.95 ? 1 : 0}
      />
      {caption}
    </g>
  );
};
