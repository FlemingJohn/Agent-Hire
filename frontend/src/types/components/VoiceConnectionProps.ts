import type { ReactNode } from "react";
import type { SessionJoin } from "@/types/session/SessionJoin";

export type VoiceConnectionProps = {
  join: SessionJoin | null;
  children: ReactNode;
};
