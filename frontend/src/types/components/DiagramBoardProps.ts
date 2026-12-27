import type { WhiteboardDiagram } from "@/types/session/WhiteboardDiagram";

export type DiagramBoardProps = {
  diagram: WhiteboardDiagram | undefined;
  waitingText: string;
  isLarge?: boolean;
};
