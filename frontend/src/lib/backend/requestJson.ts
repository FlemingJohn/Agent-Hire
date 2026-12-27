import { BackendError } from "@/lib/backend/BackendError";
import { readBackendUrl } from "@/lib/backend/readBackendUrl";

export async function requestJson<Reply>(path: string, init?: RequestInit): Promise<Reply> {
  const response = await fetch(`${readBackendUrl()}${path}`, { cache: "no-store", ...init });
  if (!response.ok) {
    const problem = await response.json().catch(() => ({ detail: response.statusText }));
    throw new BackendError(typeof problem.detail === "string" ? problem.detail : "The request was refused");
  }
  return response.json() as Promise<Reply>;
}
