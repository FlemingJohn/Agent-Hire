import type { SessionView } from "@/types/session/SessionView";
import type { StageTab } from "@/types/meeting/StageTab";

export function presenterOf(view: SessionView, tab: StageTab): string {
  const diagram = view.diagrams.find((drawn) => drawn.view === tab);
  return diagram?.drawn_by ?? "Atlas";
}
