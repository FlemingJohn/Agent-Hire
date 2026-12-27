import styles from "@/styles/meeting/CaptionBar.module.css";
import type { CaptionBarProps } from "@/types/components/CaptionBarProps";

export function CaptionBar({ latestTurn, isShown }: CaptionBarProps) {
  return (
    <div className={styles.caption} aria-live="polite">
      {isShown && latestTurn && (
        <p key={latestTurn.spoken_at} className={styles.line}>
          <span className={styles.speaker}>{latestTurn.speaker_name}</span>
          {latestTurn.text}
        </p>
      )}
    </div>
  );
}
