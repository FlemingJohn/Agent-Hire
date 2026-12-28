import { fetchFromBackend } from "@/lib/backend/fetchFromBackend";

const checks = 3;
const pauseMilliseconds = 250;

export async function isProjectReachable(projectId: string): Promise<boolean> {
  for (let check = 0; check < checks; check += 1) {
    const response = await fetchFromBackend(`/projects/${projectId}/hiring`);
    if (!response.ok) return false;
    await new Promise((resolve) => setTimeout(resolve, pauseMilliseconds));
  }
  return true;
}
