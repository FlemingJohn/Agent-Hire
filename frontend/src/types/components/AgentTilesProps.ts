import type { TeamMember } from "@/types/hiring/TeamMember";
import type { SessionView } from "@/types/session/SessionView";

export type AgentTilesProps = {
  team: TeamMember[];
  view: SessionView;
};
