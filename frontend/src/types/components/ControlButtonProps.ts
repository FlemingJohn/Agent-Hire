import type { LucideIcon } from "lucide-react";

export type ControlButtonProps = {
  shape: LucideIcon;
  label: string;
  look?: "button" | "active" | "danger";
  isDisabled?: boolean;
  onClick: () => void;
};
