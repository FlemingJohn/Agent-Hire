import { Icon } from "@/components/shared/Icon";
import styles from "@/styles/shared/StatusPill.module.css";
import type { StatusPillProps } from "@/types/components/StatusPillProps";

export function StatusPill({ look, shape, label }: StatusPillProps) {
  return (
    <span className={`${styles.pill} ${styles[look]}`}>
      <Icon shape={shape} />
      {label}
    </span>
  );
}
