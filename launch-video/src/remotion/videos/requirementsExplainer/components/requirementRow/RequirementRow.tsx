import React from "react";
import { interpolate } from "remotion";
import { LineIcon } from "@/shared/components/lineIcon/LineIcon";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { useEnterProgress } from "@/shared/hooks/useEnterProgress";
import type { RequirementRowProps } from "./RequirementRow.interface";
import styles from "./RequirementRow.module.css";

export const RequirementRow: React.FC<RequirementRowProps> = ({
  row,
  delayFrames,
}) => {
  const motion = useEnterProgress(delayFrames);

  const rowRef = useCssVariables<HTMLDivElement>({
    "--row-opacity": String(motion.opacity),
    "--row-offset-x": `${interpolate(motion.progress, [0, 1], [-30, 0])}px`,
  });

  const statusClass = row.isPartial ? styles.partialStatus : styles.status;

  return (
    <div ref={rowRef} className={styles.row}>
      <div className={styles.asks}>
        <LineIcon name={row.icon} size={34} />
        {row.asks}
      </div>
      <div className={styles.answer}>{row.answer}</div>
      <div className={statusClass}>{row.status}</div>
    </div>
  );
};
