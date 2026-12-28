import type { MeetingDecisions } from "@/types/meeting/MeetingDecisions";
import type { SummaryRow } from "@/types/meeting/SummaryRow";

export function summaryRows(decisions: MeetingDecisions): SummaryRow[] {
  return [
    ...decisions.toConfirm.map((text): SummaryRow => ({ status: "confirm", text })),
    ...decisions.stillOpen.map((text): SummaryRow => ({ status: "open", text })),
    ...decisions.plan.map((text): SummaryRow => ({ status: "agreed", text })),
  ];
}
