import type { WhiteboardView } from "@/types/session/WhiteboardView";
import type { DiagramFile } from "@/types/diagram/DiagramFile";

export type WhiteboardDiagram = {
  view: WhiteboardView;
  title: string;
  drawn_by: string;
  checked_by: string;
  file: DiagramFile;
};
