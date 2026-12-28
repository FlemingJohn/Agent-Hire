import type { BeatMap } from "@/shared/types/beatMap";
import type { VideoProject, VideoScene } from "@/shared/types/project";
import type { TimelineScene } from "@/shared/types/timeline";
import { chooseTransition } from "./chooseTransition";
import { findWordStartFrames } from "./findWordStartFrames";

function findCutSecond(scene: VideoScene, beatMap: BeatMap): number {
  if (scene.endsOnBar === undefined) {
    return beatMap.durationInSeconds;
  }
  return beatMap.downbeatTimes[scene.endsOnBar];
}

function placeWordsOnBars(
  scene: VideoScene,
  beatMap: BeatMap,
  startFrame: number,
  endFrame: number,
  fps: number,
): VideoScene {
  if (scene.templateName !== "word-pulse") {
    return scene;
  }
  const wordStartFrames = findWordStartFrames(beatMap, startFrame, endFrame, fps);
  return { ...scene, data: { ...scene.data, wordStartFrames } };
}

export function buildTimeline(
  project: VideoProject,
  beatMap: BeatMap,
): TimelineScene[] {
  const timeline: TimelineScene[] = [];
  let startFrame = 0;
  for (let index = 0; index < project.scenes.length; index += 1) {
    const scene = project.scenes[index];
    const isLastScene = index === project.scenes.length - 1;
    const cutFrame = Math.round(findCutSecond(scene, beatMap) * project.fps);
    let transition = null;
    if (!isLastScene && scene.endsOnBar !== undefined) {
      const energyBefore = beatMap.barEnergy[scene.endsOnBar - 1];
      const energyAfter = beatMap.barEnergy[scene.endsOnBar];
      transition = chooseTransition(energyBefore, energyAfter);
    }
    timeline.push({
      scene: placeWordsOnBars(scene, beatMap, startFrame, cutFrame, project.fps),
      startFrame,
      durationInFrames: cutFrame - startFrame,
      transition,
    });
    if (transition) {
      startFrame = cutFrame - transition.durationInFrames;
    } else {
      startFrame = cutFrame;
    }
  }
  return timeline;
}
