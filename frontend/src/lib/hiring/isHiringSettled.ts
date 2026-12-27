import type { HiringPhase } from "@/types/hiring/HiringPhase";

export function isHiringSettled(phase: HiringPhase): boolean {
  return phase === "waiting_for_approval" || phase === "approved" || phase === "failed";
}
