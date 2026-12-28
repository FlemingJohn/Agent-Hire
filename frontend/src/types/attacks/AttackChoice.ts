import type { LucideIcon } from "lucide-react";
import type { AttackKind } from "@/types/attacks/AttackKind";

export type AttackChoice = {
  kind: AttackKind;
  shape: LucideIcon;
  label: string;
  description: string;
};
