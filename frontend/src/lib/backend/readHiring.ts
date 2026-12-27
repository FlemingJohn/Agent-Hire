import { requestJson } from "@/lib/backend/requestJson";
import type { HiringProgress } from "@/types/hiring/HiringProgress";

export function readHiring(projectId: string): Promise<HiringProgress> {
  return requestJson<HiringProgress>(`/projects/${projectId}/hiring`);
}
