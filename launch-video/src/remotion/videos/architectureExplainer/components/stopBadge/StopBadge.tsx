import React from "react";
import { LineIcon } from "@/shared/components/lineIcon/LineIcon";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import type { StopBadgeProps } from "./StopBadge.interface";
import styles from "./StopBadge.module.css";

export const StopBadge: React.FC<StopBadgeProps> = ({ label, opacity, scale }) => {
  const badgeRef = useCssVariables<HTMLDivElement>({
    "--badge-opacity": String(opacity),
    "--badge-scale": String(scale),
  });

  return (
    <div ref={badgeRef} className={styles.badge}>
      <LineIcon name="stop" size={30} />
      <span>{label}</span>
    </div>
  );
};
