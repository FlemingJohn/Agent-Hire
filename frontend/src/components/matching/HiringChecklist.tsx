import { Check, LoaderCircle } from "lucide-react";
import { Icon } from "@/components/shared/Icon";
import { hiringSteps } from "@/lib/hiring/hiringSteps";
import styles from "@/styles/matching/HiringChecklist.module.css";
import type { HiringChecklistProps } from "@/types/components/HiringChecklistProps";

export function HiringChecklist({ phase }: HiringChecklistProps) {
  const steps = hiringSteps();
  const currentIndex = steps.findIndex((step) => step.phase === phase);

  return (
    <ol className={styles.steps} aria-label="Hiring progress">
      {steps.map(({ phase: stepPhase, label, shape }, index) => {
        const isCurrent = index === currentIndex;
        const look = isCurrent ? styles.current : index < currentIndex ? styles.done : styles.next;
        return (
          <li key={stepPhase} className={`${styles.step} ${look}`} aria-current={isCurrent ? "step" : undefined}>
            <Icon shape={isCurrent ? LoaderCircle : index < currentIndex ? Check : shape} isSpinning={isCurrent} />
            {label}
          </li>
        );
      })}
    </ol>
  );
}
