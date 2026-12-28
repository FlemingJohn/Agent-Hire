import { Icon } from "@/components/shared/Icon";
import styles from "@/styles/shared/ScreenHeading.module.css";
import type { ScreenHeadingProps } from "@/types/components/ScreenHeadingProps";

export function ScreenHeading({ shape, title, text, children }: ScreenHeadingProps) {
  return (
    <div className={styles.row}>
      <span className={styles.badge}>
        <Icon shape={shape} />
      </span>
      <div className={styles.words}>
        <h1 className={styles.title}>{title}</h1>
        {text && <p className={styles.text}>{text}</p>}
      </div>
      {children && <div className={styles.actions}>{children}</div>}
    </div>
  );
}
