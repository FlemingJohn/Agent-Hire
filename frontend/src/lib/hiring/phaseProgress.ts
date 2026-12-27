import type { HiringPhase } from "@/types/hiring/HiringPhase";

export function phaseProgress(phase: HiringPhase): number {
  const order: HiringPhase[] = ["reading_brief", "posting_jobs", "checking_identities", "running_trials", "picking_team", "waiting_for_approval"];
  if (phase === "approved" || phase === "failed") return 100;
  return Math.round(((order.indexOf(phase) + 1) / order.length) * 100);
}
