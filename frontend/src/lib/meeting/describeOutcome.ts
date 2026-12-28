import type { SessionView } from "@/types/session/SessionView";

export function describeOutcome(view: SessionView): string {
  const passed = view.work_checks.filter((check) => check.passed).length;
  const tests = `${passed} of ${view.work_checks.length} hidden tests passed`;
  return view.signed_off ? `Atlas signed off the backend plan. ${tests}.` : `The backend plan is not signed off yet. ${tests}.`;
}
