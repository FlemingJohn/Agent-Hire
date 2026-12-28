import React from "react";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import type { ExplainerHeaderProps } from "./ExplainerHeader.interface";
import styles from "./ExplainerHeader.module.css";

export const ExplainerHeader: React.FC<ExplainerHeaderProps> = ({
  label,
  title,
  opacity,
  offsetY,
}) => {
  const headerRef = useCssVariables<HTMLDivElement>({
    "--header-opacity": String(opacity),
    "--header-offset-y": `${offsetY}px`,
  });

  return (
    <div ref={headerRef} className={styles.header}>
      <span className={styles.label}>{label}</span>
      <div className={styles.title}>{title}</div>
    </div>
  );
};
