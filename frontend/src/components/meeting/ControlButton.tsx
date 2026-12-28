import { Icon } from "@/components/shared/Icon";
import styles from "@/styles/meeting/ControlBar.module.css";
import type { ControlButtonProps } from "@/types/components/ControlButtonProps";

export function ControlButton({ shape, label, text, isActive = false, isDisabled = false, onClick }: ControlButtonProps) {
  const looks = [styles.button, text ? styles.wide : "", isActive ? styles.active : ""].join(" ");

  return (
    <button type="button" className={looks} aria-label={label} title={label} disabled={isDisabled} onClick={onClick}>
      <Icon shape={shape} />
      {text && <span className={styles.buttonText}>{text}</span>}
    </button>
  );
}
