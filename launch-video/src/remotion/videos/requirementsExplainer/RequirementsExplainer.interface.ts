import type { Brand, RequirementRow } from "@/shared/types/project";

export interface RequirementsExplainerProps {
  brand: Brand;
  label: string;
  title: string;
  rows: RequirementRow[];
}
