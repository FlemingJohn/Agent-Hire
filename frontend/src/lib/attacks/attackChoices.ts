import { Bug, Star, VenetianMask } from "lucide-react";
import type { AttackChoice } from "@/types/attacks/AttackChoice";

export function attackChoices(): AttackChoice[] {
  return [
    { kind: "impersonation", shape: VenetianMask, label: "Impersonation", description: "A fake copies Atlas's name and picture, then tries to sign off work as Atlas." },
    { kind: "fake_reviews", shape: Star, label: "Fake reviews", description: "An agent makes extra accounts and gives itself five-star reviews." },
    { kind: "bad_work", shape: Bug, label: "Bad work", description: "An agent hands in broken code and marks its own work done." },
  ];
}
