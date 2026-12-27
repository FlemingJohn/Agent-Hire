import type { Candidate } from "@/types/hiring/Candidate";
import type { HiringPhase } from "@/types/hiring/HiringPhase";
import type { JobPost } from "@/types/hiring/JobPost";
import type { RoleRequirement } from "@/types/hiring/RoleRequirement";
import type { TeamMember } from "@/types/hiring/TeamMember";

export type HiringProgress = {
  project_id: string;
  project_name: string;
  phase: HiringPhase;
  goal: string;
  roles: RoleRequirement[];
  posts: JobPost[];
  candidates: Candidate[];
  team: TeamMember[];
  trials_run: number;
  problem: string;
};
