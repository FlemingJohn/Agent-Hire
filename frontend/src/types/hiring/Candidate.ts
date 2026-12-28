import type { AgentRole } from "@/types/agents/AgentRole";
import type { CandidateStatus } from "@/types/hiring/CandidateStatus";

export type Candidate = {
  agent_id: string;
  name: string;
  role: AgentRole;
  job_id: string;
  status: CandidateStatus;
  note: string;
  skills: string[];
  trial_score: number;
  trust_score: number;
};
