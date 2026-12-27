import { requestJson } from "@/lib/backend/requestJson";
import type { ActivityRecord } from "@/types/session/ActivityRecord";

export function readActivity(projectId: string): Promise<ActivityRecord[]> {
  return requestJson<ActivityRecord[]>(`/projects/${projectId}/activity`);
}
