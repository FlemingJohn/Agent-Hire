import { fetchFromBackend } from "@/lib/backend/fetchFromBackend";

export async function stayAwake(projectId: string, signal: AbortSignal): Promise<void> {
  const response = await fetchFromBackend(`/projects/${projectId}/awake`, { signal });
  await response.text();
}
