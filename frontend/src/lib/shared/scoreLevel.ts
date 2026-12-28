import type { ScoreLevel } from "@/types/components/ScoreLevel";

export function scoreLevel(score: number): ScoreLevel {
  if (score >= 80) return "high";
  if (score >= 50) return "middle";
  return "low";
}
