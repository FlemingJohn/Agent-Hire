import type React from "react";
import type { BeatMap } from "@/shared/types/beatMap";

export interface BeatPulseProps {
  beatMap: BeatMap;
  sceneStartFrame: number;
  children: React.ReactNode;
}
