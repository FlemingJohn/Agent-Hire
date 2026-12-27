import type { StageTab } from "@/types/meeting/StageTab";

export function stageTabs(): { tab: StageTab; label: string }[] {
  return [
    { tab: "architecture", label: "Architecture" },
    { tab: "class_diagram", label: "Class diagram" },
    { tab: "entity_relationship", label: "Database" },
    { tab: "notes", label: "PRD and notes" },
    { tab: "tests", label: "Hidden tests" },
  ];
}
