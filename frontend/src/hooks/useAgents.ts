"use client";

import { useCallback } from "react";
import { usePolling } from "@/hooks/usePolling";
import { listAgents } from "@/lib/backend/listAgents";

const loadedOnce = () => true;

export function useAgents() {
  const load = useCallback(() => listAgents(), []);
  return usePolling(load, 2000, loadedOnce);
}
