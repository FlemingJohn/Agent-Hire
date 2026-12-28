import React from "react";
import { LineIcon } from "@/shared/components/lineIcon/LineIcon";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { useEnterProgress } from "@/shared/hooks/useEnterProgress";
import { CardIllustration } from "../cardIllustration/CardIllustration";
import type { ProblemCardProps } from "./ProblemCard.interface";
import styles from "./ProblemCard.module.css";

export const ProblemCard: React.FC<ProblemCardProps> = ({
  card,
  delayFrames,
}) => {
  const motion = useEnterProgress(delayFrames);
  const metric = useEnterProgress(delayFrames + 40);

  const cardRef = useCssVariables<HTMLDivElement>({
    "--card-opacity": String(motion.opacity),
    "--card-offset-y": `${motion.offsetY}px`,
    "--metric-opacity": String(metric.opacity),
    "--metric-scale": String(0.8 + 0.2 * metric.progress),
  });

  return (
    <div ref={cardRef} className={styles.card}>
      <CardIllustration kind={card.illustration} delayFrames={delayFrames} />
      <div className={styles.questionRow}>
        <LineIcon name={card.icon} size={34} />
        <div className={styles.question}>{card.question}</div>
      </div>
      <div className={styles.metricRow}>
        <div className={styles.metric}>{card.metric}</div>
        <div className={styles.metricCaption}>{card.metricCaption}</div>
      </div>
      <div className={styles.answer}>{card.answer}</div>
    </div>
  );
};
