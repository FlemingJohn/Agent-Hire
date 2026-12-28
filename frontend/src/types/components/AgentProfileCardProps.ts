import type { AgentLesson } from "@/types/agents/AgentLesson";
import type { AgentProfile } from "@/types/agents/AgentProfile";

export type AgentProfileCardProps = {
  profile: AgentProfile;
  lessons: AgentLesson[];
};
