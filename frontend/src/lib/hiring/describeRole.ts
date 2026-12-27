import type { AgentRole } from "@/types/agents/AgentRole";

export function describeRole(role: AgentRole): string {
  const titles: Record<AgentRole, string> = {
    project_manager: "Project manager",
    frontend_developer: "Frontend developer",
    backend_developer: "Backend developer",
  };
  return titles[role];
}
