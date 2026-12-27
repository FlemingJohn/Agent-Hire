import type { SidePanelKind } from "@/types/meeting/SidePanelKind";
import type { SessionView } from "@/types/session/SessionView";

export type ControlBarProps = {
  view: SessionView;
  isVoiceEnabled: boolean;
  areCaptionsShown: boolean;
  sidePanel: SidePanelKind;
  isStopBusy: boolean;
  onToggleCaptions: () => void;
  onToggleStop: () => void;
  onChooseSidePanel: (panel: SidePanelKind) => void;
};
