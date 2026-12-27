import { sendJson } from "@/lib/backend/sendJson";
import type { HiringProgress } from "@/types/hiring/HiringProgress";

export function decideTeam(projectId: string, approved: boolean): Promise<HiringProgress> {
  return sendJson<HiringProgress>(`/projects/${projectId}/approval`, { approved });
}
