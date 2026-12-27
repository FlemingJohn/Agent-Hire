import type { DiagramFile } from "@/types/diagram/DiagramFile";
import type { DiagramItem } from "@/types/diagram/DiagramItem";

export function restoreItems(file: DiagramFile): DiagramItem[] {
  return file.items.map((savedItem) => ({
    id: savedItem.id,
    type: "item",
    position: { x: savedItem.x, y: savedItem.y },
    data: { name: savedItem.name, rows: savedItem.rows, kind: file.kind },
    draggable: false,
    selectable: false,
  }));
}
