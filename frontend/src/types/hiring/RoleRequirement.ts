import type { AgentRole } from "@/types/agents/AgentRole";

export type RoleRequirement = {
  role: AgentRole;
  skills: string[];
  reason: string;
};
