import { Icon } from "@/components/shared/Icon";
import styles from "@/styles/meeting/ControlBar.module.css";
import type { ControlButtonProps } from "@/types/components/ControlButtonProps";

export function ControlButton({ shape, label, look = "button", isDisabled = false, onClick }: ControlButtonProps) {
  return (
    <button type="button" className={styles[look]} aria-label={label} title={label} disabled={isDisabled} onClick={onClick}>
      <Icon shape={shape} />
    </button>
  );
}
