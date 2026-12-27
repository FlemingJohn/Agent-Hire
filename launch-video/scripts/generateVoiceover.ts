import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";
import { defaultProject } from "../src/data/defaultProject";
import type { VideoScene, Voiceover } from "../src/shared/types/project";

const GNANI_TEXT_TO_SPEECH_URL = "https://api.vachana.ai/api/v1/tts/inference";

async function speakScene(
  scene: VideoScene,
  voiceover: Voiceover,
  apiKey: string,
): Promise<Buffer> {
  const response = await fetch(GNANI_TEXT_TO_SPEECH_URL, {
    method: "POST",
    headers: {
      "X-API-Key-ID": apiKey,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      text: scene.narration,
      voice: voiceover.voice,
      model: "timbre-v2.5",
      language: voiceover.language,
      audio_config: {
        sample_rate: 24000,
        encoding: "linear_pcm",
        num_channels: 1,
        sample_width: 2,
        container: "wav",
      },
    }),
  });
  if (!response.ok) {
    throw new Error(`Gnani text to speech failed for ${scene.id}: ${response.status} ${await response.text()}`);
  }
  return Buffer.from(await response.arrayBuffer());
}

async function generateVoiceover() {
  const apiKey = process.env.GNANI_API_KEY;
  if (!apiKey) {
    console.log("GNANI_API_KEY is not set, so the video renders without a voiceover.");
    process.exit(1);
  }
  const folder = path.join("public", defaultProject.voiceover.folder);
  await mkdir(folder, { recursive: true });
  for (const scene of defaultProject.scenes) {
    const audio = await speakScene(scene, defaultProject.voiceover, apiKey);
    const file = path.join(folder, `${scene.id}.wav`);
    await writeFile(file, audio);
    console.log(`Saved ${file}`);
  }
}

generateVoiceover();
