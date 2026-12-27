"use client";

import { useCallback } from "react";
import { usePolling } from "@/hooks/usePolling";
import { readSession } from "@/lib/backend/readSession";

const neverFinished = () => false;

export function useSessionView(projectId: string) {
  const load = useCallback(() => readSession(projectId), [projectId]);
  return usePolling(load, 1200, neverFinished);
}
