import type { SampleBrief } from "@/types/hiring/SampleBrief";

export type SampleBriefsProps = {
  onChoose: (sample: SampleBrief) => void;
};
