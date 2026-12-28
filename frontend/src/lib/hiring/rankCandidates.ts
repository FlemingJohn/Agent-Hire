import type { Candidate } from "@/types/hiring/Candidate";

function rankOf(candidate: Candidate): number {
  if (candidate.status === "picked") return 1000;
  if (candidate.status === "rejected") return -1;
  return candidate.trust_score || candidate.trial_score;
}

export function rankCandidates(candidates: Candidate[]): Candidate[] {
  return [...candidates].sort((first, second) => rankOf(second) - rankOf(first));
}
