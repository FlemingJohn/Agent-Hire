import type { WhiteboardView } from "@/types/session/WhiteboardView";

export function whiteboardViews(): { view: WhiteboardView; label: string }[] {
  return [
    { view: "architecture", label: "Architecture" },
    { view: "class_diagram", label: "Class diagram" },
    { view: "entity_relationship", label: "Database" },
  ];
}
