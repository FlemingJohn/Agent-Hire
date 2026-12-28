import { AudioLines, Building2, Coins, KeyRound, NotebookPen, ShieldCheck, Snowflake } from "lucide-react";
import { FactRow } from "@/components/agents/FactRow";
import { AgentAvatar } from "@/components/shared/AgentAvatar";
import { SkillChips } from "@/components/shared/SkillChips";
import { Icon } from "@/components/shared/Icon";
import { ScoreMeter } from "@/components/shared/ScoreMeter";
import { describePermission } from "@/lib/hiring/describePermission";
import { describeRole } from "@/lib/hiring/describeRole";
import { roleShape } from "@/lib/hiring/roleShape";
import styles from "@/styles/agents/AgentsScreen.module.css";
import type { AgentProfileCardProps } from "@/types/components/AgentProfileCardProps";

export function AgentProfileCard({ profile, lessons }: AgentProfileCardProps) {
  return (
    <article id={profile.agent_id} className={profile.frozen ? styles.frozen : styles.card}>
      <div className={styles.cardTop}>
        <AgentAvatar agentId={profile.agent_id} name={profile.name} />
        <div>
          <h2 className={styles.name}>{profile.name}</h2>
          <p className={styles.role}>
            <Icon shape={roleShape(profile.role)} />
            {describeRole(profile.role)}
          </p>
        </div>
        <ScoreMeter score={profile.reputation} label="reputation" />
      </div>
      <p>{profile.headline}</p>
      <SkillChips skills={profile.skills} />
      <dl className={styles.facts}>
        <FactRow shape={Building2} label="Owner">{profile.owner_name}</FactRow>
        <FactRow shape={Coins} label="Rate">{Math.round(profile.tokens_per_hour / 1000)}k tokens per hour</FactRow>
        <FactRow shape={AudioLines} label="Voice">{profile.voice}</FactRow>
        <FactRow shape={KeyRound} label="Key"><span className={styles.key}>{profile.public_key}</span></FactRow>
        <FactRow shape={ShieldCheck} label="Allowed to">{profile.permissions.map(describePermission).join(", ")}</FactRow>
      </dl>
      {lessons.length > 0 && (
        <section>
          <h3 className={styles.notebookHeading}>
            <Icon shape={NotebookPen} />
            Private notebook
          </h3>
          <ul className={styles.lessons}>
            {lessons.map((lesson) => <li key={lesson.learned_at}>{lesson.text}</li>)}
          </ul>
        </section>
      )}
      {profile.flags.map((flag) => (
        <p key={flag} className={styles.flag}>
          <Icon shape={Snowflake} />
          Frozen: {flag}
        </p>
      ))}
    </article>
  );
}
