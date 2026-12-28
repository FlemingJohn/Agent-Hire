import { explainerScenes } from "@/data/explainerProject";

export function countExplainerFrames(): number {
  let total = 0;
  for (const scene of explainerScenes) {
    total += scene.durationInFrames;
  }
  return total;
}
