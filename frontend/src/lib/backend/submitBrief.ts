import { requestJson } from "@/lib/backend/requestJson";
import type { BriefCreated } from "@/types/hiring/BriefCreated";

export function submitBrief(projectName: string, briefText: string, briefFile: File | null): Promise<BriefCreated> {
  const form = new FormData();
  form.append("project_name", projectName);
  form.append("brief_text", briefText);
  if (briefFile) form.append("brief_file", briefFile);
  return requestJson<BriefCreated>("/briefs", { method: "POST", body: form });
}
