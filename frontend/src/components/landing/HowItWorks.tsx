"use client";

import { Icon } from "@/components/shared/Icon";
import { useVisibleStep } from "@/hooks/useVisibleStep";
import { howItWorksSteps } from "@/lib/landing/howItWorksSteps";
import styles from "@/styles/landing/HowItWorks.module.css";

export function HowItWorks() {
  const steps = howItWorksSteps();
  const { visibleStep, stepElements } = useVisibleStep(steps.length);
  const shown = steps[visibleStep];

  return (
    <section className={styles.section} id="how-it-works">
      <h2 className={styles.heading}>How it works</h2>
      <div className={styles.grid}>
        <div>
          {steps.map((step, index) => (
            <div
              key={step.title}
              ref={(element) => {
                stepElements.current[index] = element;
              }}
              data-step={index}
              className={index === visibleStep ? styles.current : styles.step}
            >
              <span className={styles.stepNumber}>
                <Icon shape={step.shape} />
                Step {index + 1}
              </span>
              <b className={styles.stepTitle}>{step.title}</b>
              <p>{step.text}</p>
            </div>
          ))}
        </div>
        <div className={styles.view} aria-live="polite">
          <span className={styles.viewTitle}>{shown.title}</span>
          {shown.lines.map((line) => (
            <span key={line}>{line}</span>
          ))}
          <span className={styles.viewCaption}>{visibleStep + 1} of {steps.length}</span>
        </div>
      </div>
    </section>
  );
}
