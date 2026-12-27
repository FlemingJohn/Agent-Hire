"use client";

import { useEffect, useRef, useState } from "react";

export function useVisibleStep(stepCount: number) {
  const [visibleStep, setVisibleStep] = useState(0);
  const stepElements = useRef<(HTMLElement | null)[]>([]);

  useEffect(() => {
    const watcher = new IntersectionObserver(
      (entries) => entries.forEach((entry) => entry.isIntersecting && setVisibleStep(Number((entry.target as HTMLElement).dataset.step))),
      { rootMargin: "-45% 0px -45% 0px" },
    );
    stepElements.current.slice(0, stepCount).forEach((element) => element && watcher.observe(element));
    return () => watcher.disconnect();
  }, [stepCount]);

  return { visibleStep, stepElements };
}
