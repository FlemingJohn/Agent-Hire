"use client";

import { useEffect, useRef, useState } from "react";
import { readingMilliseconds } from "@/lib/meeting/readingMilliseconds";
import type { CaptionState } from "@/types/meeting/CaptionState";
import type { SessionTurn } from "@/types/session/SessionTurn";

const noTurns: SessionTurn[] = [];

export function useCaptions(turns: SessionTurn[] = noTurns, isVoiceEnabled: boolean): CaptionState {
  const [shownIndex, setShownIndex] = useState<number | null>(null);
  const shownSince = useRef(0);
  const lastIndex = turns.length - 1;
  const shownText = shownIndex === null ? "" : (turns[shownIndex]?.text ?? "");

  useEffect(() => {
    if (lastIndex < 0 || shownIndex === lastIndex) return;
    const skipsAhead = shownIndex === null || isVoiceEnabled;
    const readyAt = skipsAhead ? 0 : shownSince.current + readingMilliseconds(shownText);
    const timer = setTimeout(() => {
      shownSince.current = Date.now();
      setShownIndex(skipsAhead ? lastIndex : shownIndex + 1);
    }, Math.max(0, readyAt - Date.now()));
    return () => clearTimeout(timer);
  }, [lastIndex, shownIndex, shownText, isVoiceEnabled]);

  return { turn: shownIndex === null ? undefined : turns[shownIndex], isCatchingUp: shownIndex !== null && shownIndex < lastIndex };
}
