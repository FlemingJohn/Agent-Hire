import React from "react";
import styles from "./DiagramNode.module.css";

export const PersonFigure: React.FC = () => {
  return (
    <svg className={styles.figure} viewBox="0 0 84 84">
      <circle cx={42} cy={24} r={18} fill="#191919" />
      <path d="M 10 82 L 10 70 Q 10 46 42 46 Q 74 46 74 70 L 74 82 Z" fill="#191919" />
      <path d="M 34 47 L 42 60 L 50 47 Z" fill="#ffffff" />
    </svg>
  );
};
