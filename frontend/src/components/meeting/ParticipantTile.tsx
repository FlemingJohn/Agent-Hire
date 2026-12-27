import { Mic, Volume2 } from "lucide-react";
import { Icon } from "@/components/shared/Icon";
import { avatarColor } from "@/lib/meeting/avatarColor";
import styles from "@/styles/meeting/ParticipantTile.module.css";
import type { ParticipantTileProps } from "@/types/components/ParticipantTileProps";

export function ParticipantTile({ participantId, name, role, isSpeaking }: ParticipantTileProps) {
  return (
    <div className={isSpeaking ? styles.speaking : styles.tile} aria-label={`${name}${isSpeaking ? ", speaking" : ""}`}>
      <span className={styles.state}>
        <Icon shape={isSpeaking ? Volume2 : Mic} />
      </span>
      <span className={styles.avatar} style={{ background: avatarColor(participantId) }}>
        {name.charAt(0)}
      </span>
      <span className={styles.name}>
        {name} <span className={styles.role}>· {role}</span>
      </span>
    </div>
  );
}
