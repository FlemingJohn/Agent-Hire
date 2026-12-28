import { Icon } from "@/components/shared/Icon";
import styles from "@/styles/meeting/MeetingSummary.module.css";
import type { StatTileProps } from "@/types/components/StatTileProps";

export function StatTile({ shape, value, label }: StatTileProps) {
  return (
    <div className={styles.tile}>
      <Icon shape={shape} />
      <b className={styles.value}>{value}</b>
      <span className={styles.label}>{label}</span>
    </div>
  );
}
