import { Handle, Position } from "@xyflow/react";
import { isMethodDivider } from "@/lib/diagram/isMethodDivider";
import styles from "@/styles/whiteboard/BoardItemCard.module.css";
import type { BoardItemCardProps } from "@/types/components/BoardItemCardProps";

export function BoardItemCard({ data }: BoardItemCardProps) {
  return (
    <article className={`${styles.card} ${styles[data.kind]}`}>
      <Handle className={styles.handle} type="target" position={Position.Left} isConnectable={false} />
      <div className={styles.name}>{data.name}</div>
      {data.rows.length > 0 && (
        <div className={styles.rows}>
          {data.rows.map((row) =>
            isMethodDivider(row.text) ? <div key={row.id} className={styles.divider} /> : <div key={row.id} className={styles.row}>{row.text}</div>,
          )}
        </div>
      )}
      <Handle className={styles.handle} type="source" position={Position.Right} isConnectable={false} />
    </article>
  );
}
