import styles from "@/styles/meeting/CaptionBar.module.css";
import type { CaptionBarProps } from "@/types/components/CaptionBarProps";

export function CaptionBar({ latestTurn, isShown, isWaitingForAgents }: CaptionBarProps) {
  return (
    <div className={styles.caption} aria-live="polite">
      {isWaitingForAgents && <p className={styles.line}>Agents are joining the room…</p>}
      {!isWaitingForAgents && isShown && latestTurn && (
        <p key={latestTurn.spoken_at} className={styles.line}>
          <span className={styles.speaker}>{latestTurn.speaker_name}</span>
          {latestTurn.text}
        </p>
      )}
    </div>
  );
}
