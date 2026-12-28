import { Icon } from "@/components/shared/Icon";
import styles from "@/styles/attacks/AttackLabScreen.module.css";
import type { AttackChoiceCardProps } from "@/types/components/AttackChoiceCardProps";

export function AttackChoiceCard({ choice, isChosen, isDisabled, onRun }: AttackChoiceCardProps) {
  return (
    <button type="button" className={`${styles.choice} ${isChosen ? styles.chosen : ""}`} aria-pressed={isChosen} disabled={isDisabled} onClick={onRun}>
      <Icon shape={choice.shape} />
      <b>{choice.label}</b>
      <span className={styles.description}>{choice.description}</span>
    </button>
  );
}
