import { WaitingRows } from "@/components/matching/WaitingRows";
import styles from "@/styles/matching/RoleColumn.module.css";

export function WaitingColumn() {
  return (
    <div className={styles.column}>
      <WaitingRows count={4} />
    </div>
  );
}
