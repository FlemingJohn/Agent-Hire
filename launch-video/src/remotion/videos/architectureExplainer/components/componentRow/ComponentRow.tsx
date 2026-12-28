import React from "react";
import { LineIcon } from "@/shared/components/lineIcon/LineIcon";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { useEnterProgress } from "@/shared/hooks/useEnterProgress";
import type { ComponentRowProps } from "./ComponentRow.interface";
import styles from "./ComponentRow.module.css";

export const ComponentRow: React.FC<ComponentRowProps> = ({
  component,
  delayFrames,
  activeStepNumber,
}) => {
  const enter = useEnterProgress(delayFrames);
  const isActive = activeStepNumber > 0;

  const rowRef = useCssVariables<HTMLDivElement>({
    "--row-opacity": String(enter.opacity),
    "--row-offset-y": `${enter.offsetY / 2}px`,
    "--row-border": isActive ? "#191919" : "#e9e9e7",
    "--row-fill": isActive ? "#f7f7f5" : "#ffffff",
    "--badge-opacity": isActive ? "1" : "0",
  });

  return (
    <div ref={rowRef} className={styles.row}>
      <div className={styles.iconBox}>
        <LineIcon name={component.icon} size={28} />
      </div>
      <div className={styles.text}>
        <div className={styles.name}>{component.name}</div>
        <div className={styles.detail}>{component.detail}</div>
      </div>
      <div className={styles.badge}>{activeStepNumber}</div>
    </div>
  );
};
