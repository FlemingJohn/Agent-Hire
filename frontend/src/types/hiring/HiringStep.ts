import type { LucideIcon } from "lucide-react";
import type { HiringPhase } from "@/types/hiring/HiringPhase";

export type HiringStep = {
  phase: HiringPhase;
  label: string;
  shape: LucideIcon;
};
