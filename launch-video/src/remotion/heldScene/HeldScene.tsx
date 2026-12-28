import React from "react";
import { Sequence } from "remotion";
import { HoldPoint } from "./components/holdPoint/HoldPoint";
import type { HeldSceneProps } from "./HeldScene.interface";

export const HeldScene: React.FC<HeldSceneProps> = ({
  waitFrames,
  holdFromFrame,
  children,
}) => {
  return (
    <Sequence from={waitFrames ?? 0}>
      <HoldPoint holdFromFrame={holdFromFrame}>{children}</HoldPoint>
    </Sequence>
  );
};
