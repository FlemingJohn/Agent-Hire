import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { LineIcon } from "@/shared/components/lineIcon/LineIcon";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { useEnterProgress } from "@/shared/hooks/useEnterProgress";
import { CIRCLE_SIZE, STATION_TOP, STATION_WIDTH } from "../../stationLayout";
import type { SolutionStationProps } from "./SolutionStation.interface";
import styles from "./SolutionStation.module.css";

export const SolutionStation: React.FC<SolutionStationProps> = ({
  step,
  number,
  centerX,
  reachedFrame,
}) => {
  const frame = useCurrentFrame();
  const enter = useEnterProgress(8 + number * 4);
  const reached = useEnterProgress(reachedFrame);
  const isReached = frame >= reachedFrame;
  const bump = interpolate(frame, [reachedFrame, reachedFrame + 6, reachedFrame + 14], [1, 1.14, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });

  const stationRef = useCssVariables<HTMLDivElement>({
    "--station-top": `${STATION_TOP}px`,
    "--station-left": `${centerX - STATION_WIDTH / 2}px`,
    "--station-width": `${STATION_WIDTH}px`,
    "--station-opacity": String(enter.opacity),
    "--station-offset-y": `${enter.offsetY}px`,
    "--circle-size": `${CIRCLE_SIZE}px`,
    "--circle-fill": isReached ? `rgba(25, 25, 25, ${reached.progress})` : "#ffffff",
    "--circle-icon": isReached && reached.progress > 0.5 ? "#ffffff" : "#191919",
    "--circle-scale": String(bump),
  });

  return (
    <div ref={stationRef} className={styles.station}>
      <div className={styles.circle}>
        <LineIcon name={step.icon} size={38} />
        <div className={styles.number}>{number}</div>
      </div>
      <div className={styles.name}>{step.name}</div>
      <div className={styles.detail}>{step.detail}</div>
    </div>
  );
};
