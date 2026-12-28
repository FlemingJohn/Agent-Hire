import type { StageTab } from "@/types/meeting/StageTab";
import type { SessionView } from "@/types/session/SessionView";

export function followedTab(view: SessionView): StageTab {
  if (view.finished) return "summary";
  if (view.work_checks.length > 0) return "tests";
  return view.diagrams.at(-1)?.view ?? "notes";
}
