import styles from "@/styles/session/SessionScreen.module.css";
import type { WorkChecksPaneProps } from "@/types/components/WorkChecksPaneProps";

export function WorkChecksPane({ checks, isSignedOff }: WorkChecksPaneProps) {
  return (
    <div className={styles.widePane}>
      <h3 className={styles.paneTitle}>Hidden tests {isSignedOff ? "· signed off by Atlas" : ""}</h3>
      {checks.length === 0 ? (
        <p className={styles.paneEmpty}>Atlas runs these when Forge hands in the seat booking work.</p>
      ) : (
        <ul className={styles.paneList}>
          {checks.map((check) => (
            <li key={check.test_name} className={check.passed ? styles.passed : styles.failed}>
              {check.passed ? "Passed" : "Failed"}: {check.test_name}, {check.detail}
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
