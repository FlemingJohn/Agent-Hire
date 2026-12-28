import { isProjectReachable } from "@/lib/backend/isProjectReachable";
import { submitBrief } from "@/lib/backend/submitBrief";
import type { BriefCreated } from "@/types/hiring/BriefCreated";

const mostTries = 4;

export async function createBrief(projectName: string, briefText: string, briefFile: File | null): Promise<BriefCreated> {
  for (let tries = 1; ; tries += 1) {
    const brief = await submitBrief(projectName, briefText, briefFile);
    if (tries === mostTries || (await isProjectReachable(brief.project_id))) return brief;
  }
}
