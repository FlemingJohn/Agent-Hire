"use client";

import { SessionScreen } from "@/components/session/SessionScreen";
import { AppHeader } from "@/components/shared/AppHeader";
import { useSessionJoin } from "@/hooks/useSessionJoin";
import screen from "@/styles/shared/Screen.module.css";
import type { JoinScreenProps } from "@/types/components/JoinScreenProps";

export function JoinScreen({ inviteCode }: JoinScreenProps) {
  const { join, problem } = useSessionJoin("", inviteCode);
  if (join) return <SessionScreen projectId={join.project_id} inviteCode={inviteCode} />;

  return (
    <>
      <AppHeader currentStep="session" />
      <main className={screen.screen}>
        <h1 className={screen.heading}>Joining the session</h1>
        <p className={problem ? screen.problem : screen.hint}>{problem || "Checking your invite link"}</p>
      </main>
    </>
  );
}
