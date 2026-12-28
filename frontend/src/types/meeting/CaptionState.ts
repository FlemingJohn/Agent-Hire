import type { SessionTurn } from "@/types/session/SessionTurn";

export type CaptionState = {
  turn: SessionTurn | undefined;
  isCatchingUp: boolean;
};
