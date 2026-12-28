import React from "react";
import { LineIcon } from "@/shared/components/lineIcon/LineIcon";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { useEnterProgress } from "@/shared/hooks/useEnterProgress";
import type { AskChipProps } from "./AskChip.interface";
import styles from "./AskChip.module.css";

export const AskChip: React.FC<AskChipProps> = ({ ask, delayFrames }) => {
  const motion = useEnterProgress(delayFrames);

  const chipRef = useCssVariables<HTMLDivElement>({
    "--chip-opacity": String(motion.opacity),
    "--chip-offset-y": `${motion.offsetY}px`,
  });

  return (
    <div ref={chipRef} className={styles.chip}>
      <LineIcon name={ask.icon} size={28} />
      <span>{ask.text}</span>
    </div>
  );
};
