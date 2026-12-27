import { sendJson } from "@/lib/backend/sendJson";

export function resumeProject(projectId: string): Promise<{ stopped: boolean }> {
  return sendJson(`/projects/${projectId}/resume`);
}
