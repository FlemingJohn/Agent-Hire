import type { ReactNode } from "react";
import type { ListRowLook } from "@/types/components/ListRowLook";

export type ListRowProps = {
  lead: ReactNode;
  title: ReactNode;
  meta?: ReactNode;
  trail?: ReactNode;
  trailLabel?: string;
  look?: ListRowLook;
};
