"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { decideTeam } from "@/lib/backend/decideTeam";
import { startSession } from "@/lib/backend/startSession";

export function useTeamApproval(projectId: string) {
  const router = useRouter();
  const [isBusy, setIsBusy] = useState(false);
  const [problem, setProblem] = useState("");

  const startMeeting = async (isApproved: boolean) => {
    setIsBusy(true);
    setProblem("");
    try {
      if (!isApproved) await decideTeam(projectId, true);
      await startSession(projectId);
      router.push(`/projects/${projectId}/session`);
    } catch (error) {
      setProblem(error instanceof Error ? error.message : "The meeting could not start");
      setIsBusy(false);
    }
  };

  const startOver = async () => {
    await decideTeam(projectId, false).catch(() => null);
    router.push("/brief");
  };

  return { isBusy, problem, startMeeting, startOver };
}
