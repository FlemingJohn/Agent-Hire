import { Ban, ShieldCheck } from "lucide-react";
import { AgentAvatar } from "@/components/shared/AgentAvatar";
import { SkillChips } from "@/components/shared/SkillChips";
import { Icon } from "@/components/shared/Icon";
import { ScoreMeter } from "@/components/shared/ScoreMeter";
import { StatusPill } from "@/components/shared/StatusPill";
import styles from "@/styles/matching/CandidateRow.module.css";
import type { CandidateRowProps } from "@/types/components/CandidateRowProps";

export function CandidateRow({ candidate }: CandidateRowProps) {
  const isPicked = candidate.status === "picked";
  const isRejected = candidate.status === "rejected";
  const look = isPicked ? styles.picked : isRejected ? styles.rejected : "";

  return (
    <li className={`${styles.row} ${look}`} aria-label={isPicked ? `${candidate.name}, picked` : candidate.name}>
      <AgentAvatar agentId={candidate.agent_id} name={candidate.name} isPicked={isPicked} />
      <div className={styles.words}>
        <div className={styles.top}>
          <b className={styles.name}>{candidate.name}</b>
          {!isRejected && (
            <span className={styles.checked} title="Key verified">
              <Icon shape={ShieldCheck} />
            </span>
          )}
          {candidate.trial_score > 0 && <span className={styles.meta}>trial {candidate.trial_score}</span>}
        </div>
        {isRejected ? <p className={styles.meta}>{candidate.note}</p> : <SkillChips skills={candidate.skills.slice(0, 2)} />}
      </div>
      {isRejected && <StatusPill look="warning" shape={Ban} label="Blocked" />}
      {!isRejected && candidate.trust_score > 0 && <ScoreMeter score={candidate.trust_score} label="trust" />}
    </li>
  );
}
