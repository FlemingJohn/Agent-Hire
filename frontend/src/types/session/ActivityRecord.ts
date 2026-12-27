export type ActivityRecord = {
  agent_id: string;
  project_id: string;
  action: string;
  reason: string;
  allowed: boolean;
  recorded_at: string;
};
