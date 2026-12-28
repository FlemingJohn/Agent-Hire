"use client";

import { ArrowRight, Headphones, LoaderCircle, Lock, Pause, UserCheck } from "lucide-react";
import { WaitingColumn } from "@/components/matching/WaitingColumn";
import { AppHeader } from "@/components/shared/AppHeader";
import { Button } from "@/components/shared/Button";
import { Icon } from "@/components/shared/Icon";
import { ScreenHeading } from "@/components/shared/ScreenHeading";
import { TeamCard } from "@/components/team/TeamCard";
import { useHiringProgress } from "@/hooks/useHiringProgress";
import { useTeamApproval } from "@/hooks/useTeamApproval";
import screen from "@/styles/shared/Screen.module.css";
import styles from "@/styles/team/TeamScreen.module.css";
import type { ProjectScreenProps } from "@/types/components/ProjectScreenProps";

export function TeamScreen({ projectId }: ProjectScreenProps) {
  const { value: progress, problem } = useHiringProgress(projectId);
  const approval = useTeamApproval(projectId);
  const team = progress?.team ?? [];
  const isApproved = progress?.phase === "approved";
  const canStart = isApproved || progress?.phase === "waiting_for_approval";
  const tokens = team.reduce((total, member) => total + member.tokens_per_hour, 0);
  const skillsOf = (agentId: string) => progress?.candidates.find((candidate) => candidate.agent_id === agentId)?.skills ?? [];

  return (
    <>
      <AppHeader currentStep="team" />
      <main className={screen.wide}>
        <ScreenHeading
          shape={UserCheck}
          title={progress ? "Your team is ready" : "Loading your team"}
          text={progress ? `Picked from ${progress.candidates.length} applicants by skill, reputation and a short trial task.` : undefined}
        >
          {!isApproved && <Button variant="quiet" isDisabled={approval.isBusy} onClick={approval.startOver}>Start over</Button>}
          <Button variant="primary" isDisabled={approval.isBusy || !canStart} onClick={() => approval.startMeeting(isApproved)}>
            {approval.isBusy ? "Opening the meeting room" : isApproved ? "Join the meeting" : "Approve and start the meeting"}
            <Icon shape={approval.isBusy ? LoaderCircle : ArrowRight} isSpinning={approval.isBusy} />
          </Button>
        </ScreenHeading>
        <div className={styles.cards}>
          {team.map((member) => <TeamCard key={member.agent_id} member={member} skills={skillsOf(member.agent_id)} />)}
          {!progress && ["first", "second", "third"].map((name) => <WaitingColumn key={name} />)}
        </div>
        <div className={styles.next}>
          <p className={styles.fact}>
            <Icon shape={Headphones} />
            The team plans your project out loud. You can listen or read the captions.
          </p>
          <p className={styles.fact}>
            <Icon shape={Pause} />
            You can stop every agent at any time.
          </p>
          <p className={styles.fact}>
            <Icon shape={Lock} />
            {Math.round(tokens / 1000)}k tokens per hour in total, held in escrow until Atlas signs off.
          </p>
        </div>
        {problem && <p className={screen.problem} role="alert">{problem}</p>}
        {approval.problem && <p className={screen.problem} role="alert">{approval.problem}</p>}
      </main>
    </>
  );
}
