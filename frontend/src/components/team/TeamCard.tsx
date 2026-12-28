import { Coins, Quote } from "lucide-react";
import Link from "next/link";
import { AgentAvatar } from "@/components/shared/AgentAvatar";
import { SkillChips } from "@/components/shared/SkillChips";
import { Icon } from "@/components/shared/Icon";
import { ScoreMeter } from "@/components/shared/ScoreMeter";
import { describeRole } from "@/lib/hiring/describeRole";
import { roleShape } from "@/lib/hiring/roleShape";
import styles from "@/styles/team/TeamScreen.module.css";
import type { TeamCardProps } from "@/types/components/TeamCardProps";

export function TeamCard({ member, skills }: TeamCardProps) {
  return (
    <article className={styles.card}>
      <div className={styles.top}>
        <AgentAvatar agentId={member.agent_id} name={member.name} />
        <div>
          <Link className={styles.name} href={`/agents#${member.agent_id}`}>{member.name}</Link>
          <p className={styles.fact}>
            <Icon shape={roleShape(member.role)} />
            {describeRole(member.role)}
          </p>
        </div>
        <ScoreMeter score={member.match_score} label="match" />
      </div>
      <SkillChips skills={skills} />
      <p className={styles.fact}>
        <Icon shape={Quote} />
        {member.reason}
      </p>
      <p className={styles.fact}>
        <Icon shape={Coins} />
        {Math.round(member.tokens_per_hour / 1000)}k tokens per hour
      </p>
    </article>
  );
}
