import type { AttackChoice } from "@/types/attacks/AttackChoice";

export function attackChoices(): AttackChoice[] {
  return [
    { kind: "impersonation", label: "Impersonation" },
    { kind: "fake_reviews", label: "Fake reviews" },
    { kind: "bad_work", label: "Bad work" },
  ];
}
