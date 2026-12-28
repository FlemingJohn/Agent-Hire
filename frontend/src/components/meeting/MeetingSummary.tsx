"use client";

import { CircleHelp, Download, FlaskConical, MessageCircleQuestion, Plus, Workflow } from "lucide-react";
import { StatTile } from "@/components/meeting/StatTile";
import { SummaryTable } from "@/components/meeting/SummaryTable";
import { Button } from "@/components/shared/Button";
import { Icon } from "@/components/shared/Icon";
import { LinkButton } from "@/components/shared/LinkButton";
import { decisionsOf } from "@/lib/meeting/decisionsOf";
import { describeOutcome } from "@/lib/meeting/describeOutcome";
import { downloadText } from "@/lib/meeting/downloadText";
import { planAsMarkdown } from "@/lib/meeting/planAsMarkdown";
import { summaryRows } from "@/lib/meeting/summaryRows";
import styles from "@/styles/meeting/MeetingSummary.module.css";
import type { MeetingSummaryProps } from "@/types/components/MeetingSummaryProps";

export function MeetingSummary({ view }: MeetingSummaryProps) {
  const decisions = decisionsOf(view);
  const passed = view.work_checks.filter((check) => check.passed).length;

  return (
    <div className={styles.summary}>
      <div className={styles.top}>
        <div>
          <h2 className={styles.heading}>Your kickoff is done</h2>
          <p className={styles.outcome}>{describeOutcome(view)}</p>
        </div>
        <div className={styles.actions}>
          <Button variant="primary" onClick={() => downloadText("kickoff-plan.md", planAsMarkdown(view))}>
            <Icon shape={Download} />
            Download the plan
          </Button>
          <LinkButton variant="plain" href="/brief">
            <Icon shape={Plus} />
            New project
          </LinkButton>
        </div>
      </div>
      <div className={styles.tiles}>
        <StatTile shape={FlaskConical} value={`${passed} of ${view.work_checks.length}`} label="hidden tests passed" />
        <StatTile shape={CircleHelp} value={String(decisions.toConfirm.length)} label="to confirm" />
        <StatTile shape={MessageCircleQuestion} value={String(decisions.stillOpen.length)} label="still open" />
        <StatTile shape={Workflow} value={String(view.diagrams.length)} label="diagrams drawn" />
      </div>
      <SummaryTable rows={summaryRows(decisions)} />
    </div>
  );
}
