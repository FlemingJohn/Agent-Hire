import { mkdir, writeFile } from "node:fs/promises";
import path from "node:path";
import explainerLines from "../narration/explainer-lines.json";

const GNANI_TEXT_TO_SPEECH_URL = "https://api.vachana.ai/api/v1/tts/inference";

async function speakLine(text: string, apiKey: string): Promise<Buffer> {
  const response = await fetch(GNANI_TEXT_TO_SPEECH_URL, {
    method: "POST",
    headers: {
      "X-API-Key-ID": apiKey,
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      text,
      voice: explainerLines.voice,
      model: explainerLines.model,
      language: explainerLines.language,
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
    throw new Error(`Gnani text to speech failed: ${response.status} ${await response.text()}`);
  }
  return Buffer.from(await response.arrayBuffer());
}

async function generateExplainerVoiceover() {
  const apiKey = process.env.GNANI_API_KEY;
  if (!apiKey) {
    console.log("GNANI_API_KEY is not set, so the explainers render without a voiceover.");
    process.exit(1);
  }
  const folder = path.join("public", explainerLines.folder);
  await mkdir(folder, { recursive: true });
  for (const line of explainerLines.lines) {
    const audio = await speakLine(line.text, apiKey);
    const file = path.join(folder, `${line.name}.wav`);
    await writeFile(file, audio);
    console.log(`Saved ${file}`);
  }
}

generateExplainerVoiceover();
