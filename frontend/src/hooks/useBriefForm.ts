"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { createBrief } from "@/lib/backend/createBrief";
import type { SampleBrief } from "@/types/hiring/SampleBrief";

const shortestBrief = 20;

export function useBriefForm() {
  const router = useRouter();
  const [projectName, setProjectName] = useState("");
  const [briefText, setBriefText] = useState("");
  const [briefFile, setBriefFile] = useState<File | null>(null);
  const [isSending, setIsSending] = useState(false);
  const [problem, setProblem] = useState("");
  const textLength = briefText.trim().length;
  const hasBrief = briefFile !== null || textLength >= shortestBrief;
  const hint = hasBrief ? "" : textLength > 0 ? "Write at least a sentence or two." : "Add a brief to continue.";

  const chooseSample = (sample: SampleBrief) => {
    setProjectName(sample.projectName);
    setBriefText(sample.briefText);
    setBriefFile(null);
  };

  const submit = async () => {
    setIsSending(true);
    setProblem("");
    try {
      const name = projectName.trim();
      const created = await createBrief(name.length > 1 ? name : "Your project", briefText, briefFile);
      router.push(`/projects/${created.project_id}/matching`);
    } catch (error) {
      setProblem(error instanceof Error ? error.message : "The brief could not be sent");
      setIsSending(false);
    }
  };

  return { projectName, setProjectName, briefText, setBriefText, briefFile, setBriefFile, chooseSample, isSending, hasBrief, hint, problem, submit };
}
