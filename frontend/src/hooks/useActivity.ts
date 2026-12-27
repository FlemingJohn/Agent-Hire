"use client";

import { useCallback } from "react";
import { usePolling } from "@/hooks/usePolling";
import { readActivity } from "@/lib/backend/readActivity";

const neverFinished = () => false;

export function useActivity(projectId: string) {
  const load = useCallback(() => readActivity(projectId), [projectId]);
  return usePolling(load, 2000, neverFinished);
}
