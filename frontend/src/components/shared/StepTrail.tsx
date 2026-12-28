import { Check } from "lucide-react";
import { Icon } from "@/components/shared/Icon";
import { flowSteps } from "@/lib/shared/flowSteps";
import styles from "@/styles/shared/StepTrail.module.css";
import type { StepTrailProps } from "@/types/components/StepTrailProps";

export function StepTrail({ currentStep }: StepTrailProps) {
  const steps = flowSteps();
  const currentIndex = steps.findIndex(({ step }) => step === currentStep);

  return (
    <ol className={styles.steps} aria-label="Progress">
      {steps.map(({ step, label, shape }, index) => {
        const look = index < currentIndex ? styles.done : index === currentIndex ? styles.current : styles.next;
        return (
          <li key={step} className={`${styles.step} ${look}`} aria-current={index === currentIndex ? "step" : undefined}>
            <Icon shape={index < currentIndex ? Check : shape} />
            {label}
          </li>
        );
      })}
    </ol>
  );
}
