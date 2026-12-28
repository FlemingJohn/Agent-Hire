import { staticFile } from "remotion";
import explainerLines from "../../../narration/explainer-lines.json";
import type { VideoScene } from "@/shared/types/project";

async function hasFile(file: string): Promise<boolean> {
  const response = await fetch(staticFile(file), { method: "HEAD" });
  return response.ok;
}

export async function attachExplainerVoiceover(scenes: VideoScene[]): Promise<VideoScene[]> {
  const attached: VideoScene[] = [];
  for (const scene of scenes) {
    const file = `${explainerLines.folder}/${scene.id}.wav`;
    if (await hasFile(file)) {
      attached.push({ ...scene, voiceoverFile: file });
    } else {
      attached.push({ ...scene, voiceoverFile: undefined });
    }
  }
  return attached;
}
