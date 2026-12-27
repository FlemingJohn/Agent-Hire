export function readBackendUrl(): string {
  return process.env.NEXT_PUBLIC_AGENTHIRE_BACKEND_URL ?? "";
}
