import Link from "next/link";
import { AgentMark } from "@/components/shared/AgentMark";
import { ListRow } from "@/components/shared/ListRow";
import { describeRole } from "@/lib/hiring/describeRole";
import { initialsOf } from "@/lib/hiring/initialsOf";
import listStyles from "@/styles/shared/ListRow.module.css";
import styles from "@/styles/team/TeamScreen.module.css";
import type { TeamRowProps } from "@/types/components/TeamRowProps";

export function TeamRow({ member }: TeamRowProps) {
  return (
    <ListRow
      lead={<AgentMark>{initialsOf(member.name)}</AgentMark>}
      title={
        <>
          <Link className={styles.profileLink} href={`/agents#${member.agent_id}`}>{member.name}</Link>{" "}
          <span className={listStyles.meta}>· {describeRole(member.role)}</span>
        </>
      }
      meta={member.reason}
      trail={member.match_score}
      trailLabel="match"
    />
  );
}
