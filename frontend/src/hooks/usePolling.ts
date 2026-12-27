"use client";

import { useEffect, useState } from "react";

export function usePolling<Value>(load: () => Promise<Value>, intervalMilliseconds: number, isFinished: (value: Value) => boolean) {
  const [value, setValue] = useState<Value | null>(null);
  const [problem, setProblem] = useState("");

  useEffect(() => {
    let isActive = true;
    let timer: ReturnType<typeof setTimeout> | undefined;
    const readOnce = async () => {
      try {
        const latest = await load();
        if (!isActive) return;
        setValue(latest);
        setProblem("");
        if (!isFinished(latest)) timer = setTimeout(readOnce, intervalMilliseconds);
      } catch (error) {
        if (!isActive) return;
        setProblem(error instanceof Error ? error.message : "Could not reach the backend");
        timer = setTimeout(readOnce, intervalMilliseconds * 2);
      }
    };
    readOnce();
    return () => {
      isActive = false;
      clearTimeout(timer);
    };
  }, [load, intervalMilliseconds, isFinished]);

  return { value, problem };
}
