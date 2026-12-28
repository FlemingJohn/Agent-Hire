import { scoreLevel } from "@/lib/shared/scoreLevel";
import styles from "@/styles/shared/ScoreMeter.module.css";
import type { ScoreMeterProps } from "@/types/components/ScoreMeterProps";

export function ScoreMeter({ score, label }: ScoreMeterProps) {
  const description = `${label} ${score} out of 100`;

  return (
    <div className={`${styles.meter} ${styles[scoreLevel(score)]}`} role="img" aria-label={description} title={description}>
      <span className={styles.dial}>
        <svg className={styles.ring} viewBox="0 0 40 40">
          <circle className={styles.track} cx="20" cy="20" r="18" />
          {score > 0 && <circle className={styles.arc} cx="20" cy="20" r="18" pathLength="100" strokeDasharray={`${score} 100`} />}
        </svg>
        <b className={styles.score}>{score}</b>
      </span>
      <span className={styles.label}>{label}</span>
    </div>
  );
}
