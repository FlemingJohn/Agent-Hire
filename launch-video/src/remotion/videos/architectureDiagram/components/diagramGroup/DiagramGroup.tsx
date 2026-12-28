import React from "react";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { useEnterProgress } from "@/shared/hooks/useEnterProgress";
import type { DiagramGroupProps } from "./DiagramGroup.interface";
import styles from "./DiagramGroup.module.css";

export const DiagramGroup: React.FC<DiagramGroupProps> = ({ group }) => {
  const enter = useEnterProgress(group.delayFrames);

  const groupRef = useCssVariables<HTMLDivElement>({
    "--group-top": `${group.y}px`,
    "--group-left": `${group.x}px`,
    "--group-width": `${group.width}px`,
    "--group-height": `${group.height}px`,
    "--group-border": group.isInner ? "1.5px solid #b5b4b0" : "2px solid #191919",
    "--group-fill": group.isInner ? "#ffffff" : "#f7f7f5",
    "--label-fill": group.isInner ? "#ffffff" : "#191919",
    "--label-color": group.isInner ? "#191919" : "#ffffff",
    "--group-opacity": String(enter.opacity),
  });

  return (
    <div ref={groupRef} className={styles.group}>
      <div className={styles.label}>{group.label}</div>
    </div>
  );
};
