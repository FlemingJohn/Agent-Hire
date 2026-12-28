import React from "react";
import type { AgentBotProps } from "./AgentBot.interface";

export const AgentBot: React.FC<AgentBotProps> = ({
  x,
  y,
  scale,
  tone,
  isMasked,
}) => {
  const ink = tone === "solid" ? "#191919" : "#b5b4b0";
  const face = tone === "solid" ? "#ffffff" : "#f7f7f5";

  return (
    <g transform={`translate(${x} ${y}) scale(${scale})`}>
      <line x1={0} y1={-92} x2={0} y2={-70} stroke={ink} strokeWidth={4} />
      <circle cx={0} cy={-98} r={8} fill={ink} />
      <rect x={-52} y={-70} width={104} height={78} rx={14} fill={face} stroke={ink} strokeWidth={4} />
      <circle cx={-20} cy={-32} r={8} fill={ink} />
      <circle cx={20} cy={-32} r={8} fill={ink} />
      <line x1={-16} y1={-8} x2={16} y2={-8} stroke={ink} strokeWidth={4} strokeLinecap="round" />
      {isMasked ? (
        <rect x={-46} y={-44} width={92} height={24} rx={6} fill={ink} />
      ) : null}
      <rect x={-40} y={14} width={80} height={62} rx={10} fill={face} stroke={ink} strokeWidth={4} />
      <line x1={-40} y1={34} x2={-66} y2={58} stroke={ink} strokeWidth={4} strokeLinecap="round" />
      <line x1={40} y1={34} x2={66} y2={58} stroke={ink} strokeWidth={4} strokeLinecap="round" />
      <line x1={-18} y1={76} x2={-18} y2={102} stroke={ink} strokeWidth={4} strokeLinecap="round" />
      <line x1={18} y1={76} x2={18} y2={102} stroke={ink} strokeWidth={4} strokeLinecap="round" />
    </g>
  );
};
