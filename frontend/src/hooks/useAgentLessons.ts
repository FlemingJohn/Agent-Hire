"use client";

import { useCallback } from "react";
import { usePolling } from "@/hooks/usePolling";
import { listLessons } from "@/lib/backend/listLessons";

const keepReading = () => false;

export function useAgentLessons() {
  const load = useCallback(() => listLessons(), []);
  return usePolling(load, 5000, keepReading);
}
