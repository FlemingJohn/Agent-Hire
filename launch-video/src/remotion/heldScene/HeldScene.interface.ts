import type React from "react";

export interface HeldSceneProps {
  waitFrames?: number;
  holdFromFrame?: number;
  children: React.ReactNode;
}
