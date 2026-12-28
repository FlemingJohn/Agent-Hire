import type { SessionTurn } from "@/types/session/SessionTurn";

export type CaptionBarProps = {
  latestTurn: SessionTurn | undefined;
  isShown: boolean;
  isWaitingForAgents: boolean;
};
