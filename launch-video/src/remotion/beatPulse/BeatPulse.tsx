import React from "react";
import { AbsoluteFill } from "remotion";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import type { BeatPulseProps } from "./BeatPulse.interface";
import styles from "./BeatPulse.module.css";
import { useBeatPulse } from "./useBeatPulse";

export const BeatPulse: React.FC<BeatPulseProps> = ({
  beatMap,
  sceneStartFrame,
  children,
}) => {
  const motion = useBeatPulse(beatMap, sceneStartFrame);

  const pulseRef = useCssVariables<HTMLDivElement>({
    "--pulse-scale": String(motion.pulseScale),
  });

  return (
    <div ref={pulseRef}>
      <AbsoluteFill className={styles.pulse}>{children}</AbsoluteFill>
    </div>
  );
};
