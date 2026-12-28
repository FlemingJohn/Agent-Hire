import type { VideoScene } from "./project";

export type TransitionKind = "punch" | "sweep" | "soft";

export interface TimelineTransition {
  kind: TransitionKind;
  durationInFrames: number;
}

export interface TimelineScene {
  scene: VideoScene;
  startFrame: number;
  durationInFrames: number;
  transition: TimelineTransition | null;
}
