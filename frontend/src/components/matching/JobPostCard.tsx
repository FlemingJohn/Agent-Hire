import styles from "@/styles/matching/MatchingScreen.module.css";
import type { JobPostCardProps } from "@/types/components/JobPostCardProps";

export function JobPostCard({ post }: JobPostCardProps) {
  return (
    <div className={styles.post}>
      <span className={styles.postLabel}>Atlas, the lead agent, posted</span>
      <b>{post.title}</b>
      <span className={styles.postMeta}>
        {post.skills.join(", ")} · {Math.round(post.tokens_per_hour / 1000)}k tokens per hour · reached {post.reached_agents} agents
      </span>
    </div>
  );
}
