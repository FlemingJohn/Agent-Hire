import type { SessionNote } from "@/types/session/SessionNote";

export type NotePaneProps = {
  title: string;
  notes: SessionNote[];
  emptyText: string;
  isWide?: boolean;
};
