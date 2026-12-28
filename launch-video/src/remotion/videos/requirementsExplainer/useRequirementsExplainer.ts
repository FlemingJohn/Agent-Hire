import { useEnterProgress } from "@/shared/hooks/useEnterProgress";

const ROW_FIRST_FRAME = 18;
const ROW_GAP_FRAMES = 12;

export function rowDelay(index: number): number {
  return ROW_FIRST_FRAME + index * ROW_GAP_FRAMES;
}

export function useRequirementsExplainer() {
  const header = useEnterProgress(0);
  return { header };
}
