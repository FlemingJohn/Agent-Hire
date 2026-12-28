import { CircleCheck, CircleHelp, MessageCircleQuestion } from "lucide-react";
import { StatusPill } from "@/components/shared/StatusPill";
import styles from "@/styles/meeting/MeetingSummary.module.css";
import type { SummaryTableProps } from "@/types/components/SummaryTableProps";

const looks = {
  confirm: { look: "caution", shape: CircleHelp, label: "Please confirm", meaning: "Your brief did not say, so the team chose this" },
  open: { look: "warning", shape: MessageCircleQuestion, label: "Still open", meaning: "Nobody has answered this yet" },
  agreed: { look: "good", shape: CircleCheck, label: "Agreed", meaning: "The team will build this" },
} as const;

export function SummaryTable({ rows }: SummaryTableProps) {
  return (
    <table className={styles.table}>
      <thead>
        <tr>
          <th scope="col">Status</th>
          <th scope="col">What it is about</th>
          <th scope="col" className={styles.meaning}>What it means</th>
        </tr>
      </thead>
      <tbody>
        {rows.map(({ status, text }) => {
          const { look, shape, label, meaning } = looks[status];
          return (
            <tr key={`${status}-${text}`}>
              <td><StatusPill look={look} shape={shape} label={label} /></td>
              <td>{text}</td>
              <td className={styles.meaning}>{meaning}</td>
            </tr>
          );
        })}
      </tbody>
    </table>
  );
}
