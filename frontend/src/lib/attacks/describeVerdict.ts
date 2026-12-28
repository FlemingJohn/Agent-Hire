import { ShieldAlert, ShieldCheck, ShieldX } from "lucide-react";
import type { AttackVerdict } from "@/types/attacks/AttackVerdict";
import type { VerdictLook } from "@/types/attacks/VerdictLook";

export function describeVerdict(verdict: AttackVerdict): VerdictLook {
  const looks: Record<AttackVerdict, VerdictLook> = {
    blocked: { label: "Blocked", look: "good", shape: ShieldCheck },
    partly_got_through: { label: "Partly got through", look: "caution", shape: ShieldAlert },
    got_through: { label: "Got through", look: "warning", shape: ShieldX },
  };
  return looks[verdict];
}
