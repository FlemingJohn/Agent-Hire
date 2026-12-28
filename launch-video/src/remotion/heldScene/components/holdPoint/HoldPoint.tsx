import React from "react";
import { Freeze, useCurrentFrame } from "remotion";
import type { HoldPointProps } from "./HoldPoint.interface";

export const HoldPoint: React.FC<HoldPointProps> = ({
  holdFromFrame,
  children,
}) => {
  const frame = useCurrentFrame();

  if (holdFromFrame === undefined || frame < holdFromFrame) {
    return <>{children}</>;
  }

  return <Freeze frame={holdFromFrame}>{children}</Freeze>;
};
