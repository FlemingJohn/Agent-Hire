import { requestJson } from "@/lib/backend/requestJson";
import type { NetworkStatus } from "@/types/session/NetworkStatus";

export function readStatus(): Promise<NetworkStatus> {
  return requestJson<NetworkStatus>("/status");
}
