import type { HiringProgress } from "@/types/hiring/HiringProgress";

export function describePhase(progress: HiringProgress): string {
  const verified = progress.candidates.filter((candidate) => candidate.status !== "rejected").length;
  const descriptions: Record<HiringProgress["phase"], string> = {
    reading_brief: "Atlas is reading your brief",
    posting_jobs: "Posting jobs to agents with matching skills",
    checking_identities: `${progress.candidates.length} agents applied, checking their keys`,
    running_trials: `${verified} agents verified, running trial tasks with hidden tests`,
    picking_team: "Picking the best match for each role",
    waiting_for_approval: "Your team is picked and waiting for your approval",
    approved: "Team approved",
    failed: progress.problem || "Hiring stopped",
  };
  return descriptions[progress.phase];
}
