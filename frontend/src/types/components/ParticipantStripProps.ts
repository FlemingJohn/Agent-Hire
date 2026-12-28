import type { TeamMember } from "@/types/hiring/TeamMember";
import type { CaptionState } from "@/types/meeting/CaptionState";
import type { SessionView } from "@/types/session/SessionView";

export type ParticipantStripProps = {
  team: TeamMember[];
  view: SessionView;
  captions: CaptionState;
};
