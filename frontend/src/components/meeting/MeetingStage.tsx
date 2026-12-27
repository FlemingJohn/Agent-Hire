"use client";

import { Presentation } from "lucide-react";
import { useState } from "react";
import { NotePane } from "@/components/session/NotePane";
import { WorkChecksPane } from "@/components/session/WorkChecksPane";
import { Icon } from "@/components/shared/Icon";
import { DiagramBoard } from "@/components/whiteboard/DiagramBoard";
import { presenterOf } from "@/lib/meeting/presenterOf";
import { stageTabs } from "@/lib/meeting/stageTabs";
import styles from "@/styles/meeting/MeetingStage.module.css";
import type { MeetingStageProps } from "@/types/components/MeetingStageProps";
import type { StageTab } from "@/types/meeting/StageTab";

export function MeetingStage({ view, isPanelOpen }: MeetingStageProps) {
  const [chosenTab, setChosenTab] = useState<StageTab>("architecture");
  const diagram = view.diagrams.find((drawn) => drawn.view === chosenTab);

  return (
    <section className={styles.stage} aria-label="Shared whiteboard">
      <div className={styles.presenting}>
        <span className={styles.presentingName}>
          <Icon shape={Presentation} />
          {presenterOf(view, chosenTab)} is presenting the whiteboard
        </span>
        <div className={styles.tabs} role="tablist">
          {stageTabs().map(({ tab, label }) => (
            <button
              key={tab}
              type="button"
              role="tab"
              aria-selected={tab === chosenTab}
              className={tab === chosenTab ? styles.chosenTab : styles.tab}
              onClick={() => setChosenTab(tab)}
            >
              {label}
            </button>
          ))}
        </div>
      </div>
      <div className={styles.screen}>
        {chosenTab === "notes" && (
          <div className={styles.notes}>
            <NotePane title="PRD" notes={view.requirements} emptyText="Atlas fills this in." />
            <NotePane title="Discussion notes" notes={view.notes} emptyText="Notes appear as the agents talk." />
          </div>
        )}
        {chosenTab === "tests" && <WorkChecksPane checks={view.work_checks} isSignedOff={view.signed_off} />}
        {chosenTab !== "notes" && chosenTab !== "tests" && (
          <DiagramBoard key={`${chosenTab}-${isPanelOpen}`} diagram={diagram} waitingText="The agents draw this during the meeting." isLarge />
        )}
      </div>
    </section>
  );
}
