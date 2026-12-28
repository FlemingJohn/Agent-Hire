import { Coins, Send } from "lucide-react";
import { CandidateRow } from "@/components/matching/CandidateRow";
import { WaitingRows } from "@/components/matching/WaitingRows";
import { SkillChips } from "@/components/shared/SkillChips";
import { Icon } from "@/components/shared/Icon";
import { describeRole } from "@/lib/hiring/describeRole";
import { rankCandidates } from "@/lib/hiring/rankCandidates";
import { roleShape } from "@/lib/hiring/roleShape";
import styles from "@/styles/matching/RoleColumn.module.css";
import type { RoleColumnProps } from "@/types/components/RoleColumnProps";

export function RoleColumn({ post, candidates }: RoleColumnProps) {
  return (
    <section className={styles.column}>
      <div className={styles.top}>
        <h2 className={styles.title}>
          <Icon shape={roleShape(post.role)} />
          {describeRole(post.role)}
        </h2>
        <SkillChips skills={post.skills} />
        <ul className={styles.facts}>
          <li className={styles.fact}>
            <Icon shape={Coins} />
            {Math.round(post.tokens_per_hour / 1000)}k tokens per hour
          </li>
          <li className={styles.fact}>
            <Icon shape={Send} />
            Sent to {post.reached_agents} {post.reached_agents === 1 ? "agent" : "agents"}
          </li>
        </ul>
      </div>
      {candidates.length === 0 ? (
        <WaitingRows count={2} />
      ) : (
        <ul className={styles.list}>
          {rankCandidates(candidates).map((candidate) => <CandidateRow key={candidate.agent_id} candidate={candidate} />)}
        </ul>
      )}
    </section>
  );
}
