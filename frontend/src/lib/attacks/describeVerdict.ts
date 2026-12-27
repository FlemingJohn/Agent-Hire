import type { AttackVerdict } from "@/types/attacks/AttackVerdict";

export function describeVerdict(verdict: AttackVerdict): string {
  const words: Record<AttackVerdict, string> = {
    blocked: "Blocked",
    partly_got_through: "Partly got through",
    got_through: "Got through",
  };
  return words[verdict];
}
