import { readBackendUrl } from "@/lib/backend/readBackendUrl";

const mostTries = 16;
const pauseMilliseconds = 250;

export async function fetchFromBackend(path: string, init?: RequestInit): Promise<Response> {
  for (let tries = 1; ; tries += 1) {
    const response = await fetch(`${readBackendUrl()}${path}`, { cache: "no-store", ...init });
    const isElsewhere = response.headers.get("X-AgentHire-Elsewhere") === "yes";
    const isShuttingDown = response.headers.has("X-Vercel-Error");
    if (!(isElsewhere || isShuttingDown) || tries === mostTries) return response;
    await new Promise((resolve) => setTimeout(resolve, pauseMilliseconds));
  }
}
