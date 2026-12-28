import { ClipboardList, MonitorSmartphone, Server, type LucideIcon } from "lucide-react";
import type { AgentRole } from "@/types/agents/AgentRole";

export function roleShape(role: AgentRole): LucideIcon {
  const shapes: Record<AgentRole, LucideIcon> = {
    project_manager: ClipboardList,
    frontend_developer: MonitorSmartphone,
    backend_developer: Server,
  };
  return shapes[role];
}
