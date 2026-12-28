import type { StageTab } from "@/types/meeting/StageTab";

export function stageTabs(isFinished: boolean): { tab: StageTab; label: string }[] {
  const tabs: { tab: StageTab; label: string }[] = [
    { tab: "notes", label: "Plan and notes" },
    { tab: "architecture", label: "Architecture" },
    { tab: "class_diagram", label: "Class diagram" },
    { tab: "entity_relationship", label: "Database" },
    { tab: "tests", label: "Hidden tests" },
  ];
  return isFinished ? [{ tab: "summary", label: "Summary" }, ...tabs] : tabs;
}
