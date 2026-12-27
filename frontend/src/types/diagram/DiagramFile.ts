import type { DiagramKind } from "@/types/diagram/DiagramKind";
import type { SavedConnection } from "@/types/diagram/SavedConnection";
import type { SavedItem } from "@/types/diagram/SavedItem";

export type DiagramFile = {
  application: "boxline";
  version: 1;
  kind: DiagramKind;
  items: SavedItem[];
  connections: SavedConnection[];
};
