"use client";

import { ArrowRight, Search, UserCheck } from "lucide-react";
import { HiringChecklist } from "@/components/matching/HiringChecklist";
import { RoleColumn } from "@/components/matching/RoleColumn";
import { WaitingColumn } from "@/components/matching/WaitingColumn";
import { AppHeader } from "@/components/shared/AppHeader";
import { Icon } from "@/components/shared/Icon";
import { LinkButton } from "@/components/shared/LinkButton";
import { ScreenHeading } from "@/components/shared/ScreenHeading";
import { useHiringProgress } from "@/hooks/useHiringProgress";
import { useStayAwake } from "@/hooks/useStayAwake";
import { describePhase } from "@/lib/hiring/describePhase";
import styles from "@/styles/matching/MatchingScreen.module.css";
import screen from "@/styles/shared/Screen.module.css";
import type { ProjectScreenProps } from "@/types/components/ProjectScreenProps";

export function MatchingScreen({ projectId }: ProjectScreenProps) {
  const { value: progress, problem } = useHiringProgress(projectId);
  const isReady = progress?.phase === "waiting_for_approval" || progress?.phase === "approved";
  const hasFailed = progress?.phase === "failed";
  const posts = progress?.posts ?? [];
  const isWaiting = !isReady && !hasFailed;
  useStayAwake(projectId, isWaiting);

  return (
    <>
      <AppHeader currentStep="matching" />
      <main className={screen.wide}>
        <ScreenHeading
          shape={isReady ? UserCheck : Search}
          title={isReady ? "Your team is picked" : hasFailed ? "Hiring stopped" : "Finding your team"}
          text={progress ? `${progress.project_name} · ${describePhase(progress)}` : "Loading your project"}
        >
          {isReady && (
            <LinkButton variant="primary" href={`/projects/${projectId}/team`}>
              See your team
              <Icon shape={ArrowRight} />
            </LinkButton>
          )}
          {hasFailed && <LinkButton variant="primary" href="/brief">Try another brief</LinkButton>}
        </ScreenHeading>
        {isWaiting && <HiringChecklist phase={progress?.phase ?? "reading_brief"} />}
        <div className={styles.columns}>
          {posts.map((post) => (
            <RoleColumn key={post.job_id} post={post} candidates={progress?.candidates.filter((candidate) => candidate.job_id === post.job_id) ?? []} />
          ))}
          {isWaiting && posts.length === 0 && ["first", "second", "third"].map((name) => <WaitingColumn key={name} />)}
        </div>
        {problem && <p className={screen.problem} role="alert">{problem}</p>}
      </main>
    </>
  );
}
