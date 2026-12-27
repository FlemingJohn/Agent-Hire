"use client";

import { ArrowRight, Check } from "lucide-react";
import { AppHeader } from "@/components/shared/AppHeader";
import { Button } from "@/components/shared/Button";
import { Icon } from "@/components/shared/Icon";
import { RowList } from "@/components/shared/RowList";
import { TeamRow } from "@/components/team/TeamRow";
import { useHiringProgress } from "@/hooks/useHiringProgress";
import { useTeamApproval } from "@/hooks/useTeamApproval";
import screen from "@/styles/shared/Screen.module.css";
import styles from "@/styles/team/TeamScreen.module.css";
import type { ProjectScreenProps } from "@/types/components/ProjectScreenProps";

export function TeamScreen({ projectId }: ProjectScreenProps) {
  const { value: progress } = useHiringProgress(projectId);
  const approval = useTeamApproval(projectId);
  const team = progress?.team ?? [];
  const isApproved = approval.isApproved || progress?.phase === "approved";
  const tokens = team.reduce((total, member) => total + member.tokens_per_hour, 0);
  const applicants = progress?.candidates.length ?? 0;

  return (
    <>
      <AppHeader currentStep="team" />
      <main className={screen.screen}>
        <div>
          <h1 className={screen.heading}>Your team is ready</h1>
          <p className={screen.subheading}>Picked from {applicants} applicants by skill, reputation and a short trial task.</p>
        </div>
        <RowList>
          {team.map((member) => <TeamRow key={member.agent_id} member={member} />)}
        </RowList>
        <div className={screen.summary}>
          <span>{team.length} agents</span>
          <span>{Math.round(tokens / 1000)}k tokens per hour in total, held in escrow until Atlas signs off</span>
        </div>
        {isApproved ? (
          <div className={screen.actions}>
            <p className={styles.doneNote}>
              <Icon shape={Check} />
              Team approved. The agents start with a kickoff meeting.
            </p>
            <Button variant="primary" isDisabled={approval.isBusy} onClick={approval.joinSession}>
              Join session
              <Icon shape={ArrowRight} />
            </Button>
          </div>
        ) : (
          <div className={screen.actions}>
            <Button variant="primary" isDisabled={approval.isBusy || progress?.phase !== "waiting_for_approval"} onClick={approval.approve}>
              Approve team
              <Icon shape={Check} />
            </Button>
            <Button variant="quiet" onClick={approval.startOver}>Start over</Button>
          </div>
        )}
        {approval.problem && <p className={screen.problem}>{approval.problem}</p>}
      </main>
    </>
  );
}
