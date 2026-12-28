"use client";

import { useEffect } from "react";
import { stayAwake } from "@/lib/backend/stayAwake";

const pauseMilliseconds = 1000;

export function useStayAwake(projectId: string, isWorking: boolean) {
  useEffect(() => {
    if (!isWorking) return;
    const stopper = new AbortController();
    let timer: ReturnType<typeof setTimeout> | undefined;
    const holdOpen = async () => {
      await stayAwake(projectId, stopper.signal).catch(() => undefined);
      if (!stopper.signal.aborted) timer = setTimeout(holdOpen, pauseMilliseconds);
    };
    holdOpen();
    return () => {
      stopper.abort();
      clearTimeout(timer);
    };
  }, [projectId, isWorking]);
}
