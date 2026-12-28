import type { LucideIcon } from "lucide-react";

export type NotePaneProps = {
  shape: LucideIcon;
  title: string;
  notes: string[];
  emptyText: string;
  isWide?: boolean;
};
