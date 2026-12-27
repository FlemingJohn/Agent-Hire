import { requestJson } from "@/lib/backend/requestJson";
import type { SessionView } from "@/types/session/SessionView";

export function readSession(projectId: string): Promise<SessionView> {
  return requestJson<SessionView>(`/projects/${projectId}/session`);
}
