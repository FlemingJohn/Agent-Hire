import type { AgentRole } from "@/types/agents/AgentRole";

export type TeamMember = {
  agent_id: string;
  name: string;
  role: AgentRole;
  reason: string;
  match_score: number;
  tokens_per_hour: number;
};
