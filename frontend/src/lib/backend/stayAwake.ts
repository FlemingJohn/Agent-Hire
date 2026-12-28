import { readBackendUrl } from "@/lib/backend/readBackendUrl";

export async function stayAwake(projectId: string, signal: AbortSignal): Promise<void> {
  const response = await fetch(`${readBackendUrl()}/projects/${projectId}/awake`, { cache: "no-store", signal });
  await response.text();
}
