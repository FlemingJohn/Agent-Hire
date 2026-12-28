import { staticFile } from "remotion";
import type { VideoProject, VideoScene } from "@/shared/types/project";

async function hasFile(file: string): Promise<boolean> {
  const response = await fetch(staticFile(file), { method: "HEAD" });
  return response.ok;
}

async function attachToScene(
  scene: VideoScene,
  project: VideoProject,
): Promise<VideoScene> {
  const file = `${project.voiceover.folder}/${scene.id}.wav`;
  if (await hasFile(file)) {
    return { ...scene, voiceoverFile: file };
  }
  return { ...scene, voiceoverFile: undefined };
}

export async function attachVoiceover(
  project: VideoProject,
): Promise<VideoProject> {
  const scenes: VideoScene[] = [];
  for (const scene of project.scenes) {
    scenes.push(await attachToScene(scene, project));
  }
  return { ...project, scenes };
}
