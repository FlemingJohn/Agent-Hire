import { useEnterProgress } from "@/shared/hooks/useEnterProgress";

const TILE_FIRST_FRAME = 16;
const TILE_GAP_FRAMES = 8;

export function tileDelay(index: number): number {
  return TILE_FIRST_FRAME + index * TILE_GAP_FRAMES;
}

export function useStackExplainer() {
  const header = useEnterProgress(0);
  return { header };
}
