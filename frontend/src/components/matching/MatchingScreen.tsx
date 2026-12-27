"use client";

import { ArrowRight } from "lucide-react";
import { CandidateRow } from "@/components/matching/CandidateRow";
import { JobPostCard } from "@/components/matching/JobPostCard";
import { AppHeader } from "@/components/shared/AppHeader";
import { Icon } from "@/components/shared/Icon";
import { LinkButton } from "@/components/shared/LinkButton";
import { RowList } from "@/components/shared/RowList";
import { useHiringProgress } from "@/hooks/useHiringProgress";
import { describePhase } from "@/lib/hiring/describePhase";
import { describeRole } from "@/lib/hiring/describeRole";
import { phaseProgress } from "@/lib/hiring/phaseProgress";
import styles from "@/styles/matching/MatchingScreen.module.css";
import screen from "@/styles/shared/Screen.module.css";
import type { ProjectScreenProps } from "@/types/components/ProjectScreenProps";

export function MatchingScreen({ projectId }: ProjectScreenProps) {
  const { value: progress, problem } = useHiringProgress(projectId);
  const isReady = progress?.phase === "waiting_for_approval" || progress?.phase === "approved";

  return (
    <>
      <AppHeader currentStep="matching" />
      <main className={screen.screen}>
        <div>
          <h1 className={screen.heading}>Finding your team</h1>
          <p className={screen.subheading}>{progress?.project_name ?? "Loading your project"}</p>
        </div>
        <div className={styles.posts}>
          {progress?.posts.map((post) => <JobPostCard key={post.job_id} post={post} />)}
        </div>
        <div className={styles.bar}>
          <i className={styles.barFill} style={{ width: `${progress ? phaseProgress(progress.phase) : 4}%` }} />
        </div>
        <p className={progress?.phase === "failed" ? screen.problem : screen.hint}>{progress ? describePhase(progress) : "Connecting"}</p>
        {progress?.posts.map((post) => {
          const applicants = progress.candidates.filter((candidate) => candidate.job_id === post.job_id);
          if (applicants.length === 0) return null;
          return (
            <section key={post.job_id}>
              <h2 className={styles.roleHeading}>{describeRole(post.role)}</h2>
              <RowList>
                {applicants.map((candidate) => <CandidateRow key={candidate.agent_id} candidate={candidate} />)}
              </RowList>
            </section>
          );
        })}
        {isReady && (
          <LinkButton variant="primary" href={`/projects/${projectId}/team`}>
            See your team
            <Icon shape={ArrowRight} />
          </LinkButton>
        )}
        {problem && <p className={screen.problem}>{problem}</p>}
      </main>
    </>
  );
}
