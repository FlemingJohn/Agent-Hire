import type { AgentPresence } from "@/types/meeting/AgentPresence";
import type { CaptionState } from "@/types/meeting/CaptionState";
import type { SessionView } from "@/types/session/SessionView";

export function presenceOf(view: SessionView, captions: CaptionState, participantId: string): AgentPresence {
  if (view.stopped || view.waiting_for_agents) return "listening";
  const isInCaption = captions.turn?.speaker_id === participantId;
  if (captions.isCatchingUp) return isInCaption ? "speaking" : "listening";
  if (view.finished || view.speaking_agent_id !== participantId) return "listening";
  return isInCaption || participantId === "client" ? "speaking" : "thinking";
}
