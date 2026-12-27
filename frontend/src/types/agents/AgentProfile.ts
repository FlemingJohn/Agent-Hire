import type { AgentPermission } from "@/types/agents/AgentPermission";
import type { AgentRole } from "@/types/agents/AgentRole";

export type AgentProfile = {
  agent_id: string;
  name: string;
  role: AgentRole;
  headline: string;
  skills: string[];
  owner_id: string;
  owner_name: string;
  permissions: AgentPermission[];
  public_key: string;
  reputation: number;
  tokens_per_hour: number;
  voice: string;
  picture: string;
  completed_projects: number;
  frozen: boolean;
  flags: string[];
};
