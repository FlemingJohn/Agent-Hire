import type { ConnectionData } from "@/types/diagram/ConnectionData";
import type { DiagramKind } from "@/types/diagram/DiagramKind";

export type DiagramConnectionData = ConnectionData & {
  kind: DiagramKind;
};
