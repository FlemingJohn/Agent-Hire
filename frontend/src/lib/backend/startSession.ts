import { sendJson } from "@/lib/backend/sendJson";
import type { SessionJoin } from "@/types/session/SessionJoin";

export function startSession(projectId: string): Promise<SessionJoin> {
  return sendJson<SessionJoin>(`/projects/${projectId}/session`);
}
