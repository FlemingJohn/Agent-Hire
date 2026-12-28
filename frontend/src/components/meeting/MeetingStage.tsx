"use client";

import { CircleHelp, ListChecks, MessagesSquare, Presentation } from "lucide-react";
import { MeetingSummary } from "@/components/meeting/MeetingSummary";
import { NotePane } from "@/components/session/NotePane";
import { WorkChecksPane } from "@/components/session/WorkChecksPane";
import { Icon } from "@/components/shared/Icon";
import { DiagramBoard } from "@/components/whiteboard/DiagramBoard";
import { useStageTab } from "@/hooks/useStageTab";
import { decisionsOf } from "@/lib/meeting/decisionsOf";
import { stageTabs } from "@/lib/meeting/stageTabs";
import { stageTitle } from "@/lib/meeting/stageTitle";
import styles from "@/styles/meeting/MeetingStage.module.css";
import type { MeetingStageProps } from "@/types/components/MeetingStageProps";

export function MeetingStage({ view, isPanelOpen }: MeetingStageProps) {
  const { tab: shownTab, isFollowing, choose, follow } = useStageTab(view);
  const diagram = view.diagrams.find((drawn) => drawn.view === shownTab);
  const isDiagramTab = shownTab !== "summary" && shownTab !== "notes" && shownTab !== "tests";
  const decisions = decisionsOf(view);

  return (
    <section className={styles.stage} aria-label="Shared whiteboard">
      <div className={styles.presenting}>
        <span className={styles.presentingName}>
          <Icon shape={Presentation} />
          {stageTitle(view, shownTab)}
          {!isFollowing && (
            <button type="button" className={styles.follow} onClick={follow}>
              {view.finished ? "Back to the summary" : "Follow the meeting"}
            </button>
          )}
        </span>
        <div className={styles.tabs} role="tablist">
          {stageTabs(view.finished).map(({ tab, label }) => (
            <button
              key={tab}
              type="button"
              role="tab"
              aria-selected={tab === shownTab}
              className={tab === shownTab ? styles.chosenTab : styles.tab}
              onClick={() => choose(tab)}
            >
              {label}
            </button>
          ))}
        </div>
      </div>
      <div className={styles.screen}>
        {shownTab === "summary" && <MeetingSummary view={view} />}
        {shownTab === "notes" && (
          <div className={styles.notes}>
            <NotePane shape={ListChecks} title="Plan" notes={decisions.plan} emptyText="Requirements appear here as the team agrees on them." />
            <NotePane shape={CircleHelp} title="For you to confirm" notes={decisions.toConfirm} emptyText="Choices your brief left open appear here." />
            <NotePane shape={MessagesSquare} title="Discussion notes" notes={[...decisions.discussion, ...decisions.stillOpen]} emptyText="Notes appear as the agents talk." isWide />
          </div>
        )}
        {shownTab === "tests" && <WorkChecksPane checks={view.work_checks} isSignedOff={view.signed_off} />}
        {isDiagramTab && (
          <DiagramBoard key={`${shownTab}-${isPanelOpen}`} diagram={diagram} waitingText="The agents draw this during the meeting." isLarge />
        )}
      </div>
    </section>
  );
}
