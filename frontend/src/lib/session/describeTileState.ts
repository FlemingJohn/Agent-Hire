import type { SessionView } from "@/types/session/SessionView";

export function describeTileState(view: SessionView, agentId: string): string {
  if (view.stopped) return "Stopped";
  if (view.speaking_agent_id === agentId) return "Speaking";
  if (view.finished) return "Done";
  return "Listening";
}
