"use client";

import { useState } from "react";
import { NotePane } from "@/components/session/NotePane";
import { WorkChecksPane } from "@/components/session/WorkChecksPane";
import { DiagramBoard } from "@/components/whiteboard/DiagramBoard";
import { whiteboardViews } from "@/lib/session/whiteboardViews";
import styles from "@/styles/session/SessionScreen.module.css";
import type { WhiteboardProps } from "@/types/components/WhiteboardProps";
import type { WhiteboardView } from "@/types/session/WhiteboardView";

export function Whiteboard({ view }: WhiteboardProps) {
  const [chosenView, setChosenView] = useState<WhiteboardView>("architecture");
  const diagram = view.diagrams.find((drawn) => drawn.view === chosenView);

  return (
    <div className={styles.panes}>
      <div className={styles.widePane}>
        <div className={styles.tabs} role="tablist">
          {whiteboardViews().map(({ view: option, label }) => (
            <button
              key={option}
              type="button"
              role="tab"
              aria-selected={option === chosenView}
              className={option === chosenView ? styles.chosenTab : styles.tab}
              onClick={() => setChosenView(option)}
            >
              {label}
            </button>
          ))}
        </div>
        <DiagramBoard diagram={diagram} waitingText="The agents draw this during the meeting." />
      </div>
      <NotePane title="PRD" notes={view.requirements} emptyText="Atlas fills this in." />
      <NotePane title="Discussion notes" notes={view.notes} emptyText="Notes appear as the agents talk." />
      <WorkChecksPane checks={view.work_checks} isSignedOff={view.signed_off} />
    </div>
  );
}
