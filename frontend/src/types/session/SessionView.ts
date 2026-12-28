import type { SessionNote } from "@/types/session/SessionNote";
import type { SessionTurn } from "@/types/session/SessionTurn";
import type { WhiteboardDiagram } from "@/types/session/WhiteboardDiagram";
import type { WorkCheck } from "@/types/session/WorkCheck";

export type SessionView = {
  project_id: string;
  project_name: string;
  invite_code: string;
  stopped: boolean;
  finished: boolean;
  waiting_for_agents: boolean;
  speaking_agent_id: string;
  turns: SessionTurn[];
  notes: SessionNote[];
  requirements: SessionNote[];
  diagrams: WhiteboardDiagram[];
  work_checks: WorkCheck[];
  signed_off: boolean;
};
