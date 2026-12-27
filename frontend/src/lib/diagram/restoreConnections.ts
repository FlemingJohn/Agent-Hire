import { readSavedConnectionData } from "@/lib/diagram/readSavedConnectionData";
import type { DiagramConnection } from "@/types/diagram/DiagramConnection";
import type { DiagramFile } from "@/types/diagram/DiagramFile";

export function restoreConnections(file: DiagramFile): DiagramConnection[] {
  return file.connections.map((saved) => ({
    id: saved.id,
    type: "line",
    source: saved.from,
    target: saved.to,
    data: { ...readSavedConnectionData(saved), kind: file.kind },
    selectable: false,
  }));
}
