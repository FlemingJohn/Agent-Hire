import { Check } from "lucide-react";
import { AgentMark } from "@/components/shared/AgentMark";
import { Icon } from "@/components/shared/Icon";
import { ListRow } from "@/components/shared/ListRow";
import { describeRole } from "@/lib/hiring/describeRole";
import { initialsOf } from "@/lib/hiring/initialsOf";
import listStyles from "@/styles/shared/ListRow.module.css";
import type { CandidateRowProps } from "@/types/components/CandidateRowProps";

export function CandidateRow({ candidate }: CandidateRowProps) {
  const isPicked = candidate.status === "picked";
  const isRejected = candidate.status === "rejected";
  const lead = isPicked ? <AgentMark look="filled"><Icon shape={Check} /></AgentMark> : <AgentMark>{initialsOf(candidate.name)}</AgentMark>;

  return (
    <ListRow
      look={isRejected ? "struck" : "normal"}
      lead={lead}
      title={<>{candidate.name} <span className={listStyles.meta}>· {describeRole(candidate.role)}</span></>}
      meta={candidate.note}
      trail={isRejected ? "" : candidate.trust_score || candidate.trial_score || "…"}
      trailLabel={isRejected ? "blocked" : candidate.trust_score ? "trust" : "trial"}
    />
  );
}
