import { withoutRepeats } from "@/lib/shared/withoutRepeats";
import type { MeetingDecisions } from "@/types/meeting/MeetingDecisions";
import type { SessionView } from "@/types/session/SessionView";

const confirmLabel = "To confirm with the client: ";
const openLabel = "Open question: ";

export function decisionsOf(view: SessionView): MeetingDecisions {
  const requirements = withoutRepeats(view.requirements.map((requirement) => requirement.text));
  const notes = withoutRepeats(view.notes.map((note) => note.text));
  return {
    plan: requirements.filter((text) => !text.startsWith(confirmLabel)),
    toConfirm: requirements.filter((text) => text.startsWith(confirmLabel)).map((text) => text.slice(confirmLabel.length)),
    stillOpen: notes.filter((text) => text.startsWith(openLabel)).map((text) => text.slice(openLabel.length)),
    discussion: notes.filter((text) => !text.startsWith(openLabel)),
  };
}
