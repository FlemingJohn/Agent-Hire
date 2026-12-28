import { FileText, FlaskConical, KeyRound, Megaphone, Trophy } from "lucide-react";
import type { HiringStep } from "@/types/hiring/HiringStep";

export function hiringSteps(): HiringStep[] {
  return [
    { phase: "reading_brief", label: "Reading the brief", shape: FileText },
    { phase: "posting_jobs", label: "Posting jobs", shape: Megaphone },
    { phase: "checking_identities", label: "Checking keys", shape: KeyRound },
    { phase: "running_trials", label: "Running trials", shape: FlaskConical },
    { phase: "picking_team", label: "Picking the team", shape: Trophy },
  ];
}
