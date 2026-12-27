import styles from "@/styles/session/SessionScreen.module.css";
import type { ActivityPaneProps } from "@/types/components/ActivityPaneProps";

export function ActivityPane({ records }: ActivityPaneProps) {
  const latestFirst = [...records].reverse().slice(0, 40);

  return (
    <div className={styles.panes}>
      <div className={styles.widePane}>
        <h3 className={styles.paneTitle}>What the agents did and why</h3>
        <ul className={styles.activity}>
          {latestFirst.map((record, index) => (
            <li key={`${record.recorded_at}-${index}`} className={styles.activityRow}>
              <span className={styles.activityAgent}>{record.agent_id}</span>
              <span>
                {record.action} <span className={styles.activityReason}>· {record.reason}</span>
              </span>
              <span className={record.allowed ? styles.passed : styles.failed}>{record.allowed ? "allowed" : "refused"}</span>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
