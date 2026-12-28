import type { LucideIcon } from "lucide-react";

export type ControlButtonProps = {
  shape: LucideIcon;
  label: string;
  text?: string;
  isActive?: boolean;
  isDisabled?: boolean;
  onClick: () => void;
};
