import type { AttackKind } from "@/types/attacks/AttackKind";
import type { AttackStep } from "@/types/attacks/AttackStep";
import type { AttackVerdict } from "@/types/attacks/AttackVerdict";

export type AttackReport = {
  kind: AttackKind;
  attacker_name: string;
  verdict: AttackVerdict;
  what_it_tried: string;
  how_the_network_responded: AttackStep[];
  reputation_before: number;
  reputation_after: number;
  why_it_got_through: string;
};
