import React from "react";
import { TransitionSeries, linearTiming } from "@remotion/transitions";
import { fade } from "@remotion/transitions/fade";
import { slide } from "@remotion/transitions/slide";
import { wipe } from "@remotion/transitions/wipe";
import { Easing } from "remotion";
import type { TimelineTransition } from "@/shared/types/timeline";

export function renderTransition(transition: TimelineTransition, key: string) {
  if (transition.kind === "punch") {
    return (
      <TransitionSeries.Transition
        key={key}
        presentation={slide({ direction: "from-bottom" })}
        timing={linearTiming({
          durationInFrames: transition.durationInFrames,
          easing: Easing.out(Easing.cubic),
        })}
      />
    );
  }
  if (transition.kind === "sweep") {
    return (
      <TransitionSeries.Transition
        key={key}
        presentation={wipe({ direction: "from-left" })}
        timing={linearTiming({
          durationInFrames: transition.durationInFrames,
          easing: Easing.inOut(Easing.cubic),
        })}
      />
    );
  }
  return (
    <TransitionSeries.Transition
      key={key}
      presentation={fade()}
      timing={linearTiming({ durationInFrames: transition.durationInFrames })}
    />
  );
}
