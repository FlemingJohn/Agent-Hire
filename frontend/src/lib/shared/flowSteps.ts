import { FileText, UserCheck, Users, Video } from "lucide-react";
import type { FlowStepLook } from "@/types/components/FlowStepLook";

export function flowSteps(): FlowStepLook[] {
  return [
    { step: "brief", label: "Brief", shape: FileText },
    { step: "matching", label: "Matching", shape: Users },
    { step: "team", label: "Team", shape: UserCheck },
    { step: "session", label: "Meeting", shape: Video },
  ];
}
