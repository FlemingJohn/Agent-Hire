import type { Brand, StackTile } from "@/shared/types/project";

export interface StackExplainerProps {
  brand: Brand;
  label: string;
  title: string;
  tiles: StackTile[];
}
