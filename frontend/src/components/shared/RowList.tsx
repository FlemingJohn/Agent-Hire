import styles from "@/styles/shared/ListRow.module.css";
import type { RowListProps } from "@/types/components/RowListProps";

export function RowList({ children }: RowListProps) {
  return <ul className={styles.list}>{children}</ul>;
}
