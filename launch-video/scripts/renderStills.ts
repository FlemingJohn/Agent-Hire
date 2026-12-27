import path from "node:path";
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import { defaultProject } from "../src/data/defaultProject";

async function renderStills() {
  const browserExecutable = process.env.REMOTION_BROWSER_EXECUTABLE ?? null;
  const serveUrl = await bundle({
    entryPoint: path.resolve("src/remotion/index.ts"),
    webpackOverride: (config) => ({
      ...config,
      resolve: {
        ...config.resolve,
        alias: { ...config.resolve?.alias, "@": path.resolve("src") },
      },
    }),
  });
  for (const scene of defaultProject.scenes) {
    const composition = await selectComposition({
      serveUrl,
      id: scene.id,
      browserExecutable,
    });
    const output = path.join("out", "stills", `${scene.id}.png`);
    await renderStill({
      serveUrl,
      composition,
      output,
      frame: Math.floor(scene.durationInFrames * 0.6),
      browserExecutable,
    });
    console.log(`Saved ${output}`);
  }
}

renderStills();
