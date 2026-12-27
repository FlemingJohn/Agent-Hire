import { requestJson } from "@/lib/backend/requestJson";

export function sendJson<Reply>(path: string, body?: unknown): Promise<Reply> {
  return requestJson<Reply>(path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
}
