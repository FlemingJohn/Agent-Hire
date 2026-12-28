import type { AttackChoice } from "@/types/attacks/AttackChoice";

export type AttackChoiceCardProps = {
  choice: AttackChoice;
  isChosen: boolean;
  isDisabled: boolean;
  onRun: () => void;
};
