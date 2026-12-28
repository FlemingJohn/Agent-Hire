import { Icon } from "@/components/shared/Icon";
import styles from "@/styles/session/SessionScreen.module.css";
import type { NotePaneProps } from "@/types/components/NotePaneProps";

export function NotePane({ shape, title, notes, emptyText, isWide = false }: NotePaneProps) {
  return (
    <div className={isWide ? styles.widePane : styles.pane}>
      <h3 className={styles.paneTitle}>
        <Icon shape={shape} />
        {title}
      </h3>
      {notes.length === 0 ? (
        <p className={styles.paneEmpty}>{emptyText}</p>
      ) : (
        <ul className={styles.paneList}>
          {notes.map((note, index) => <li key={`${index}-${note}`}>{note}</li>)}
        </ul>
      )}
    </div>
  );
}
