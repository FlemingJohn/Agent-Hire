"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { decideTeam } from "@/lib/backend/decideTeam";
import { startSession } from "@/lib/backend/startSession";

export function useTeamApproval(projectId: string) {
  const router = useRouter();
  const [isApproved, setIsApproved] = useState(false);
  const [isBusy, setIsBusy] = useState(false);
  const [problem, setProblem] = useState("");

  const approve = async () => {
    setIsBusy(true);
    try {
      await decideTeam(projectId, true);
      setIsApproved(true);
    } catch (error) {
      setProblem(error instanceof Error ? error.message : "The team could not be approved");
    }
    setIsBusy(false);
  };

  const joinSession = async () => {
    setIsBusy(true);
    try {
      await startSession(projectId);
      router.push(`/projects/${projectId}/session`);
    } catch (error) {
      setProblem(error instanceof Error ? error.message : "The session could not start");
      setIsBusy(false);
    }
  };

  const startOver = async () => {
    await decideTeam(projectId, false).catch(() => null);
    router.push("/brief");
  };

  return { isApproved, isBusy, problem, approve, joinSession, startOver };
}
