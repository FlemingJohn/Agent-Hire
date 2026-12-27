import styles from "@/styles/shared/StepTrail.module.css";
import type { FlowStep } from "@/types/components/FlowStep";
import type { StepTrailProps } from "@/types/components/StepTrailProps";

const steps: { step: FlowStep; label: string }[] = [
  { step: "brief", label: "Brief" },
  { step: "matching", label: "Matching" },
  { step: "team", label: "Team" },
  { step: "session", label: "Session" },
];

export function StepTrail({ currentStep }: StepTrailProps) {
  const currentIndex = steps.findIndex(({ step }) => step === currentStep);

  return (
    <ol className={styles.steps} aria-label="Progress">
      {steps.map(({ step, label }, index) => {
        const look = index < currentIndex ? styles.done : index === currentIndex ? styles.current : styles.step;
        return (
          <li key={step} className={look} aria-current={index === currentIndex ? "step" : undefined}>
            <b>{index + 1}</b>
            <span className={styles.label}>{label}</span>
          </li>
        );
      })}
    </ol>
  );
}
