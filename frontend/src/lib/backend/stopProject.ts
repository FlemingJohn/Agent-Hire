import { sendJson } from "@/lib/backend/sendJson";

export function stopProject(projectId: string): Promise<{ stopped: boolean }> {
  return sendJson(`/projects/${projectId}/stop`);
}
