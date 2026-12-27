import type { TeamMember } from "@/types/hiring/TeamMember";
import type { SidePanelKind } from "@/types/meeting/SidePanelKind";
import type { ActivityRecord } from "@/types/session/ActivityRecord";
import type { SessionView } from "@/types/session/SessionView";

export type SidePanelProps = {
  kind: SidePanelKind;
  view: SessionView;
  team: TeamMember[];
  activity: ActivityRecord[];
  onClose: () => void;
};
