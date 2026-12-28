import { Ellipsis, Volume2 } from "lucide-react";
import { Icon } from "@/components/shared/Icon";
import { avatarColor } from "@/lib/meeting/avatarColor";
import styles from "@/styles/meeting/ParticipantTile.module.css";
import type { ParticipantTileProps } from "@/types/components/ParticipantTileProps";

export function ParticipantTile({ participantId, name, role, presence }: ParticipantTileProps) {
  return (
    <div className={`${styles.tile} ${styles[presence]}`} aria-label={`${name}, ${presence}`}>
      {presence !== "listening" && (
        <span className={styles.state}>
          <Icon shape={presence === "speaking" ? Volume2 : Ellipsis} />
        </span>
      )}
      <span className={styles.avatar} style={{ background: avatarColor(participantId) }}>
        {name.charAt(0)}
      </span>
      <span className={styles.name}>
        {name} <span className={styles.role}>· {presence === "thinking" ? "Thinking" : role}</span>
      </span>
    </div>
  );
}
