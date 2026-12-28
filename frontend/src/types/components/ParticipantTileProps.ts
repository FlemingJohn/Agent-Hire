import type { AgentPresence } from "@/types/meeting/AgentPresence";

export type ParticipantTileProps = {
  participantId: string;
  name: string;
  role: string;
  presence: AgentPresence;
};
