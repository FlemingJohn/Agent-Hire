"use client";

import { useEffect, useState } from "react";
import { joinSession } from "@/lib/backend/joinSession";
import { startSession } from "@/lib/backend/startSession";
import type { SessionJoin } from "@/types/session/SessionJoin";

export function useSessionJoin(projectId: string, inviteCode: string) {
  const [join, setJoin] = useState<SessionJoin | null>(null);
  const [problem, setProblem] = useState("");

  useEffect(() => {
    let isActive = true;
    const request = inviteCode ? joinSession(inviteCode) : startSession(projectId);
    request
      .then((details) => isActive && setJoin(details))
      .catch((error) => isActive && setProblem(error instanceof Error ? error.message : "Could not join the session"));
    return () => {
      isActive = false;
    };
  }, [projectId, inviteCode]);

  return { join, problem };
}
