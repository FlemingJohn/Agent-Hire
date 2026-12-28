import { BadgeCheck, CircleCheck, CircleX, FlaskConical } from "lucide-react";
import { Icon } from "@/components/shared/Icon";
import { StatusPill } from "@/components/shared/StatusPill";
import styles from "@/styles/session/SessionScreen.module.css";
import type { WorkChecksPaneProps } from "@/types/components/WorkChecksPaneProps";

export function WorkChecksPane({ checks, isSignedOff }: WorkChecksPaneProps) {
  return (
    <div className={styles.widePane}>
      <h3 className={styles.paneTitle}>
        <Icon shape={FlaskConical} />
        Hidden tests
        {isSignedOff && <StatusPill look="good" shape={BadgeCheck} label="Signed off by Atlas" />}
      </h3>
      {checks.length === 0 ? (
        <p className={styles.paneEmpty}>Atlas runs these when the backend work is handed in.</p>
      ) : (
        <ul className={styles.checkList}>
          {checks.map((check) => (
            <li key={check.test_name} className={check.passed ? styles.passed : styles.failed}>
              <Icon shape={check.passed ? CircleCheck : CircleX} />
              <span>
                <b>{check.passed ? "Passed" : "Failed"}: {check.test_name}</b>
                <small className={styles.checkDetail}>{check.detail}</small>
              </span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}
