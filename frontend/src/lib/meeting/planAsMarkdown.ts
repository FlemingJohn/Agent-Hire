import { decisionsOf } from "@/lib/meeting/decisionsOf";
import { describeOutcome } from "@/lib/meeting/describeOutcome";
import type { SessionView } from "@/types/session/SessionView";

export function planAsMarkdown(view: SessionView): string {
  const decisions = decisionsOf(view);
  const sections = [
    { title: "Plan", lines: decisions.plan },
    { title: "Please confirm", lines: decisions.toConfirm },
    { title: "Still open", lines: decisions.stillOpen },
    { title: "Hidden tests", lines: view.work_checks.map((check) => `${check.passed ? "Passed" : "Failed"}: ${check.test_name}`) },
    { title: "Notes", lines: decisions.discussion },
    { title: "Transcript", lines: view.turns.map((turn) => `**${turn.speaker_name}:** ${turn.text}`) },
  ];
  const body = sections.filter(({ lines }) => lines.length > 0).map(({ title, lines }) => `## ${title}\n\n${lines.map((line) => `- ${line}`).join("\n")}`);
  return [`# ${view.project_name}`, describeOutcome(view), ...body].join("\n\n") + "\n";
}
