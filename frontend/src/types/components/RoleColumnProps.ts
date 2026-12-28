import type { Candidate } from "@/types/hiring/Candidate";
import type { JobPost } from "@/types/hiring/JobPost";

export type RoleColumnProps = {
  post: JobPost;
  candidates: Candidate[];
};
