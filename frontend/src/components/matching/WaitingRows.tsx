import styles from "@/styles/matching/WaitingRows.module.css";
import type { WaitingRowsProps } from "@/types/components/WaitingRowsProps";

export function WaitingRows({ count }: WaitingRowsProps) {
  return (
    <div aria-hidden="true">
      {Array.from({ length: count }, (_, index) => (
        <div key={index} className={styles.row}>
          <span className={styles.circle} />
          <span className={styles.lines}>
            <span className={styles.line} />
            <span className={styles.shortLine} />
          </span>
        </div>
      ))}
    </div>
  );
}
