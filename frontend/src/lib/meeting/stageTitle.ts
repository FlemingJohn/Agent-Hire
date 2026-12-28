import type { StageTab } from "@/types/meeting/StageTab";
import type { SessionView } from "@/types/session/SessionView";

export function stageTitle(view: SessionView, tab: StageTab): string {
  if (tab === "summary") return "What the team decided";
  if (tab === "notes") return view.finished ? "Notes from the meeting" : "The team is writing the plan";
  if (tab === "tests") return "Hidden tests on the backend work";
  const diagram = view.diagrams.find((drawn) => drawn.view === tab);
  return diagram ? `${diagram.drawn_by} drew this` : "Not drawn yet";
}
