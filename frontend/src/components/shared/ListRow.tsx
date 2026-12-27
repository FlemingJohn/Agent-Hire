import styles from "@/styles/shared/ListRow.module.css";
import type { ListRowProps } from "@/types/components/ListRowProps";

export function ListRow({ lead, title, meta, trail, trailLabel, look = "normal" }: ListRowProps) {
  const lookClass = look === "normal" ? "" : styles[look];

  return (
    <li className={`${styles.row} ${lookClass}`}>
      {lead}
      <div>
        <div className={styles.title}>{title}</div>
        {meta && <div className={styles.meta}>{meta}</div>}
      </div>
      {trail !== undefined ? (
        <div className={styles.trail}>
          {trail}
          {trailLabel && <small className={styles.trailLabel}>{trailLabel}</small>}
        </div>
      ) : (
        <span />
      )}
    </li>
  );
}
