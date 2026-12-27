import type { DiagramKind } from "@/types/diagram/DiagramKind";
import type { ItemRow } from "@/types/diagram/ItemRow";

export type DiagramItemData = {
  name: string;
  rows: ItemRow[];
  kind: DiagramKind;
};
