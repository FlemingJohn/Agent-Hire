"use client";

import { X } from "lucide-react";
import { Icon } from "@/components/shared/Icon";
import { useScrollToEnd } from "@/hooks/useScrollToEnd";
import { describeRole } from "@/lib/hiring/describeRole";
import { describeAction } from "@/lib/meeting/describeAction";
import styles from "@/styles/meeting/SidePanel.module.css";
import type { SidePanelProps } from "@/types/components/SidePanelProps";

export function SidePanel({ kind, view, team, activity, onClose }: SidePanelProps) {
  const list = useScrollToEnd<HTMLUListElement>(kind === "transcript" ? view.turns.length : 0);
  if (kind === "none") return null;
  const titles = { transcript: "Transcript", activity: "What the agents did", people: "People" };

  return (
    <aside className={styles.panel}>
      <div className={styles.heading}>
        {titles[kind]}
        <button type="button" className={styles.close} aria-label="Close panel" onClick={onClose}>
          <Icon shape={X} />
        </button>
      </div>
      <ul ref={list} className={styles.list}>
        {kind === "transcript" &&
          view.turns.map((turn) => (
            <li key={`${turn.spoken_at}-${turn.speaker_id}`}>
              <div className={styles.who}>
                {turn.speaker_name}
                {turn.cuts_off && <span className={styles.cutIn}>cut in on {turn.cuts_off}</span>}
                <span className={styles.when}>{new Date(turn.spoken_at).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" })}</span>
              </div>
              <div className={styles.text}>{turn.text}</div>
            </li>
          ))}
        {kind === "activity" &&
          [...activity].reverse().slice(0, 60).map((record, index) => (
            <li key={`${record.recorded_at}-${index}`}>
              <div className={styles.who}>
                {team.find((member) => member.agent_id === record.agent_id)?.name ?? record.agent_id} <span className={record.allowed ? styles.allowed : styles.refused}>{record.allowed ? "allowed" : "refused"}</span>
              </div>
              <div className={styles.text}>
                {describeAction(record.action)} · {record.reason}
              </div>
            </li>
          ))}
        {kind === "people" &&
          team.map((member) => (
            <li key={member.agent_id}>
              <div className={styles.who}>{member.name}</div>
              <div className={styles.text}>
                {describeRole(member.role)} · match {member.match_score} · {member.reason}
              </div>
            </li>
          ))}
        {kind === "people" && (
          <li>
            <div className={styles.who}>You</div>
            <div className={styles.text}>Client · can stop every agent at any time</div>
          </li>
        )}
      </ul>
    </aside>
  );
}
