"use client";

import { useCallback } from "react";
import { usePolling } from "@/hooks/usePolling";
import { readHiring } from "@/lib/backend/readHiring";
import { isHiringSettled } from "@/lib/hiring/isHiringSettled";
import type { HiringProgress } from "@/types/hiring/HiringProgress";

const isSettled = (progress: HiringProgress) => isHiringSettled(progress.phase);

export function useHiringProgress(projectId: string) {
  const load = useCallback(() => readHiring(projectId), [projectId]);
  return usePolling(load, 900, isSettled);
}
