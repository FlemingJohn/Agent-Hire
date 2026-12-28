"use client";

import { DiagramCanvas } from "@/components/whiteboard/DiagramCanvas";
import styles from "@/styles/whiteboard/DiagramBoard.module.css";
import type { DiagramBoardProps } from "@/types/components/DiagramBoardProps";

export function DiagramBoard({ diagram, waitingText, isLarge = false }: DiagramBoardProps) {
  if (!diagram) return <div className={isLarge ? styles.largeEmpty : styles.empty}>{waitingText}</div>;

  return (
    <div className={isLarge ? styles.largeFrame : undefined}>
      <div className={isLarge ? styles.largeBoard : styles.board}>
        <DiagramCanvas key={`${diagram.view}-${diagram.file.items.length}-${diagram.checked_by}`} file={diagram.file} />
      </div>
      <p className={styles.caption}>
        Drawn by {diagram.drawn_by}
        {diagram.checked_by ? `, checked by ${diagram.checked_by}` : ", waiting for Atlas to check"} · Boxline diagram file
      </p>
    </div>
  );
}
