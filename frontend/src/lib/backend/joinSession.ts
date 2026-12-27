import { requestJson } from "@/lib/backend/requestJson";
import type { SessionJoin } from "@/types/session/SessionJoin";

export function joinSession(inviteCode: string): Promise<SessionJoin> {
  return requestJson<SessionJoin>(`/sessions/${inviteCode}`);
}
