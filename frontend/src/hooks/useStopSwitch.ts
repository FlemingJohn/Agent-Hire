"use client";

import { useState } from "react";
import { resumeProject } from "@/lib/backend/resumeProject";
import { stopProject } from "@/lib/backend/stopProject";

export function useStopSwitch(projectId: string) {
  const [isBusy, setIsBusy] = useState(false);

  const toggle = async (isStopped: boolean) => {
    setIsBusy(true);
    await (isStopped ? resumeProject(projectId) : stopProject(projectId)).catch(() => null);
    setIsBusy(false);
  };

  return { isBusy, toggle };
}
