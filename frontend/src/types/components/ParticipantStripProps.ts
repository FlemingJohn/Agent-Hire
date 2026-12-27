import type { TeamMember } from "@/types/hiring/TeamMember";

export type ParticipantStripProps = {
  team: TeamMember[];
  speakingAgentId: string;
  isStopped: boolean;
};
