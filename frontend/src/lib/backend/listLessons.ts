import { requestJson } from "@/lib/backend/requestJson";
import type { AgentLesson } from "@/types/agents/AgentLesson";

export function listLessons(): Promise<AgentLesson[]> {
  return requestJson<AgentLesson[]>("/lessons");
}
