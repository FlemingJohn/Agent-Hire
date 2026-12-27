import type { WorkCheck } from "@/types/session/WorkCheck";

export type WorkChecksPaneProps = {
  checks: WorkCheck[];
  isSignedOff: boolean;
};
