import { sendJson } from "@/lib/backend/sendJson";
import type { AttackKind } from "@/types/attacks/AttackKind";
import type { AttackReport } from "@/types/attacks/AttackReport";

export function launchAttack(kind: AttackKind): Promise<AttackReport> {
  return sendJson<AttackReport>(`/attacks/${kind}`);
}
