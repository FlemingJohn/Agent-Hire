import { getAudioDurationInSeconds } from "@remotion/media-utils";
import { staticFile } from "remotion";
import type { VideoProject, VideoScene } from "@/shared/types/project";

const VOICEOVER_TAIL_SECONDS = 0.6;

async function findVoiceoverSeconds(file: string): Promise<number | null> {
  const response = await fetch(staticFile(file), { method: "HEAD" });
  if (!response.ok) {
    return null;
  }
  return getAudioDurationInSeconds(staticFile(file));
}

async function attachToScene(
  scene: VideoScene,
  project: VideoProject,
): Promise<VideoScene> {
  const file = `${project.voiceover.folder}/${scene.id}.wav`;
  const seconds = await findVoiceoverSeconds(file);
  if (seconds === null) {
    return { ...scene, voiceoverFile: undefined };
  }
  const voiceoverFrames = Math.ceil(
    (seconds + VOICEOVER_TAIL_SECONDS) * project.fps,
  );
  return {
    ...scene,
    voiceoverFile: file,
    durationInFrames: Math.max(scene.durationInFrames, voiceoverFrames),
  };
}

export async function attachVoiceover(
  project: VideoProject,
): Promise<VideoProject> {
  const scenes = await Promise.all(
    project.scenes.map((scene) => attachToScene(scene, project)),
  );
  return { ...project, scenes };
}
