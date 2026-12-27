import { requestJson } from "@/lib/backend/requestJson";
import type { AgentProfile } from "@/types/agents/AgentProfile";

export function listAgents(): Promise<AgentProfile[]> {
  return requestJson<AgentProfile[]>("/agents");
}
