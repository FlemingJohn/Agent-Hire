import { AgentMark } from "@/components/shared/AgentMark";
import { initialsOf } from "@/lib/hiring/initialsOf";
import { describeTileState } from "@/lib/session/describeTileState";
import styles from "@/styles/session/SessionScreen.module.css";
import type { AgentTilesProps } from "@/types/components/AgentTilesProps";

export function AgentTiles({ team, view }: AgentTilesProps) {
  const recentTurns = view.turns.slice(-4);

  return (
    <div className={`${styles.tiles} ${view.stopped ? styles.stopped : ""}`}>
      {team.map((member) => {
        const isSpeaking = !view.stopped && view.speaking_agent_id === member.agent_id;
        return (
          <div key={member.agent_id} className={isSpeaking ? styles.speaking : styles.tile}>
            <AgentMark look={isSpeaking ? "pulsing" : "normal"}>{initialsOf(member.name)}</AgentMark>
            <div>
              <b className={styles.tileName}>{member.name}</b>
              <div className={styles.tileState}>{describeTileState(view, member.agent_id)}</div>
            </div>
          </div>
        );
      })}
      <ul className={styles.transcript} aria-live="polite">
        {recentTurns.map((turn) => (
          <li key={`${turn.spoken_at}-${turn.speaker_id}`} className={styles.turn}>
            <div className={styles.turnSpeaker}>{turn.speaker_name}</div>
            <div className={styles.turnText}>{turn.text}</div>
          </li>
        ))}
      </ul>
    </div>
  );
}
