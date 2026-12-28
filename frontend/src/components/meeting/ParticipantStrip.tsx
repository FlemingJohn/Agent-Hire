import { ParticipantTile } from "@/components/meeting/ParticipantTile";
import { describeRole } from "@/lib/hiring/describeRole";
import { presenceOf } from "@/lib/meeting/presenceOf";
import styles from "@/styles/meeting/ParticipantTile.module.css";
import type { ParticipantStripProps } from "@/types/components/ParticipantStripProps";

export function ParticipantStrip({ team, view, captions }: ParticipantStripProps) {
  return (
    <div className={styles.tiles}>
      {team.map((member) => (
        <ParticipantTile
          key={member.agent_id}
          participantId={member.agent_id}
          name={member.name}
          role={describeRole(member.role)}
          presence={presenceOf(view, captions, member.agent_id)}
        />
      ))}
      <ParticipantTile participantId="client" name="You" role="Client" presence={presenceOf(view, captions, "client")} />
    </div>
  );
}
