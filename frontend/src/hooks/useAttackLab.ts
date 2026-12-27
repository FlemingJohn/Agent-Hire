"use client";

import { useState } from "react";
import { launchAttack } from "@/lib/backend/launchAttack";
import type { AttackKind } from "@/types/attacks/AttackKind";
import type { AttackReport } from "@/types/attacks/AttackReport";

export function useAttackLab() {
  const [chosen, setChosen] = useState<AttackKind | null>(null);
  const [report, setReport] = useState<AttackReport | null>(null);
  const [isRunning, setIsRunning] = useState(false);
  const [problem, setProblem] = useState("");

  const run = async (kind: AttackKind) => {
    setChosen(kind);
    setIsRunning(true);
    setProblem("");
    try {
      setReport(await launchAttack(kind));
    } catch (error) {
      setProblem(error instanceof Error ? error.message : "The attack could not run");
    }
    setIsRunning(false);
  };

  return { chosen, report, isRunning, problem, run };
}
