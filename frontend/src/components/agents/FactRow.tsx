import { Icon } from "@/components/shared/Icon";
import styles from "@/styles/agents/AgentsScreen.module.css";
import type { FactRowProps } from "@/types/components/FactRowProps";

export function FactRow({ shape, label, children }: FactRowProps) {
  return (
    <div className={styles.fact}>
      <dt>
        <Icon shape={shape} />
        {label}
      </dt>
      <dd>{children}</dd>
    </div>
  );
}
