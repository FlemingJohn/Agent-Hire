"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { createBrief } from "@/lib/backend/createBrief";

export function useBriefForm() {
  const router = useRouter();
  const [projectName, setProjectName] = useState("Campus event sign-up app");
  const [briefText, setBriefText] = useState("");
  const [briefFile, setBriefFile] = useState<File | null>(null);
  const [isPasting, setIsPasting] = useState(false);
  const [isSending, setIsSending] = useState(false);
  const [problem, setProblem] = useState("");
  const hasBrief = briefFile !== null || briefText.trim().length > 0;

  const submit = async () => {
    setIsSending(true);
    setProblem("");
    try {
      const created = await createBrief(projectName.trim() || "Your project", briefText, briefFile);
      router.push(`/projects/${created.project_id}/matching`);
    } catch (error) {
      setProblem(error instanceof Error ? error.message : "The brief could not be sent");
      setIsSending(false);
    }
  };

  return { projectName, setProjectName, briefText, setBriefText, briefFile, setBriefFile, isPasting, setIsPasting, isSending, hasBrief, problem, submit };
}
