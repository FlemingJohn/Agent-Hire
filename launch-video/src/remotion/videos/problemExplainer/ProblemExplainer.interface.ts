import type { Brand, ProblemAsk, ProblemCard } from "@/shared/types/project";

export interface ProblemExplainerProps {
  brand: Brand;
  label: string;
  title: string;
  cards: ProblemCard[];
  asksLabel: string;
  asks: ProblemAsk[];
  source: string;
}
