import React from "react";

export const StudentFigure: React.FC<{ x: number; opacity: number }> = ({ x, opacity }) => {
  return (
    <g opacity={opacity} transform={`translate(${x} 0)`}>
      <circle cx={0} cy={104} r={22} fill="#ffffff" stroke="#191919" strokeWidth={3} />
      <path d="M -34 196 L -34 172 Q -34 136 0 136 Q 34 136 34 172 L 34 196 Z" fill="#ffffff" stroke="#191919" strokeWidth={3} />
    </g>
  );
};
