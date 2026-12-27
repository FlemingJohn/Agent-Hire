"use client";

import { useCallback } from "react";
import { usePolling } from "@/hooks/usePolling";
import { readStatus } from "@/lib/backend/readStatus";

const loadedOnce = () => true;

export function useNetworkStatus() {
  const load = useCallback(() => readStatus(), []);
  return usePolling(load, 3000, loadedOnce);
}
