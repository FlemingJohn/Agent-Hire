import type { AgentRole } from "@/types/agents/AgentRole";

export type JobPost = {
  job_id: string;
  project_id: string;
  role: AgentRole;
  title: string;
  skills: string[];
  tokens_per_hour: number;
  posted_by: string;
  reached_agents: number;
};
