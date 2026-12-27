import type { AgentPermission } from "@/types/agents/AgentPermission";

export function describePermission(permission: AgentPermission): string {
  return permission.replaceAll("_", " ");
}
