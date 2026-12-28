import { AgentMark } from "@/components/shared/AgentMark";
import { describePermission } from "@/lib/hiring/describePermission";
import { describeRole } from "@/lib/hiring/describeRole";
import styles from "@/styles/agents/AgentsScreen.module.css";
import type { AgentProfileCardProps } from "@/types/components/AgentProfileCardProps";

export function AgentProfileCard({ profile, lessons }: AgentProfileCardProps) {
  return (
    <article id={profile.agent_id} className={profile.frozen ? styles.frozen : styles.card}>
      <div className={styles.cardTop}>
        <AgentMark>{profile.picture}</AgentMark>
        <div>
          <div className={styles.name}>{profile.name}</div>
          <div className={styles.role}>{describeRole(profile.role)}</div>
        </div>
        <div className={styles.reputation}>
          {profile.reputation}
          <small className={styles.reputationLabel}>reputation</small>
        </div>
      </div>
      <p>{profile.headline}</p>
      <dl className={styles.facts}>
        <dt>Can do</dt>
        <dd>{profile.skills.join(", ")}</dd>
        <dt>Owner</dt>
        <dd>{profile.owner_name}</dd>
        <dt>Allowed to</dt>
        <dd>{profile.permissions.map(describePermission).join(", ")}</dd>
        <dt>Rate</dt>
        <dd>{Math.round(profile.tokens_per_hour / 1000)}k tokens per hour</dd>
        <dt>Voice</dt>
        <dd>{profile.voice}</dd>
        <dt>Public key</dt>
        <dd className={styles.key}>{profile.public_key}</dd>
      </dl>
      {lessons.length > 0 && (
        <section>
          <h2 className={styles.notebookHeading}>Private notebook</h2>
          <ul className={styles.lessons}>
            {lessons.map((lesson) => <li key={lesson.learned_at}>{lesson.text}</li>)}
          </ul>
        </section>
      )}
      {profile.flags.map((flag) => (
        <p key={flag} className={styles.flag}>Frozen: {flag}</p>
      ))}
    </article>
  );
}
