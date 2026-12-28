import React from "react";
import { BadWorkDrawing } from "./BadWorkDrawing";
import type { CardIllustrationProps } from "./CardIllustration.interface";
import { FakeReviewsDrawing } from "./FakeReviewsDrawing";
import { ImpersonationDrawing } from "./ImpersonationDrawing";

export const CardIllustration: React.FC<CardIllustrationProps> = ({
  kind,
  delayFrames,
}) => {
  if (kind === "impersonation") {
    return <ImpersonationDrawing delayFrames={delayFrames} />;
  }
  if (kind === "fake-reviews") {
    return <FakeReviewsDrawing delayFrames={delayFrames} />;
  }
  return <BadWorkDrawing delayFrames={delayFrames} />;
};
