import { useEnterProgress } from "@/shared/hooks/useEnterProgress";

const CARD_FIRST_FRAME = 16;
const CARD_GAP_FRAMES = 22;
const ASKS_FRAME = 120;
const ASK_GAP_FRAMES = 6;

export function cardDelay(index: number): number {
  return CARD_FIRST_FRAME + index * CARD_GAP_FRAMES;
}

export function askDelay(index: number): number {
  return ASKS_FRAME + 8 + index * ASK_GAP_FRAMES;
}

export function useProblemExplainer() {
  const header = useEnterProgress(0);
  const asks = useEnterProgress(ASKS_FRAME);
  return { header, asks };
}
