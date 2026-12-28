import React from "react";
import { AbsoluteFill, Audio, staticFile } from "remotion";
import { TransitionSeries } from "@remotion/transitions";
import musicBeats from "@/data/musicBeats.json";
import type { BeatMap } from "@/shared/types/beatMap";
import type { VideoProject, VideoScene } from "@/shared/types/project";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { BeatPulse } from "./beatPulse/BeatPulse";
import styles from "./FullVideo.module.css";
import { HeldScene } from "./heldScene/HeldScene";
import { renderScene } from "./renderScene";
import { buildTimeline } from "./timeline/buildTimeline";
import { renderTransition } from "./timeline/renderTransition";

const beatMap: BeatMap = musicBeats;

function hasVoiceover(scenes: VideoScene[]): boolean {
  for (const scene of scenes) {
    if (scene.voiceoverFile) {
      return true;
    }
  }
  return false;
}

export const FullVideo: React.FC<VideoProject> = (project) => {
  const timeline = buildTimeline(project, beatMap);
  const backdropRef = useCssVariables<HTMLDivElement>({
    "--bg-color": project.brand.backgroundColor,
  });
  const musicVolume = hasVoiceover(project.scenes)
    ? project.music.volumeUnderVoiceover
    : project.music.volume;

  const items: React.ReactNode[] = [];
  for (const entry of timeline) {
    items.push(
      <TransitionSeries.Sequence
        key={entry.scene.id}
        durationInFrames={entry.durationInFrames}
      >
        <BeatPulse beatMap={beatMap} sceneStartFrame={entry.startFrame}>
          <HeldScene
            waitFrames={entry.scene.waitFrames}
            holdFromFrame={entry.scene.holdFromFrame}
          >
            {renderScene(entry.scene, project.brand)}
          </HeldScene>
        </BeatPulse>
        {entry.scene.voiceoverFile ? (
          <Audio src={staticFile(entry.scene.voiceoverFile)} />
        ) : null}
      </TransitionSeries.Sequence>,
    );
    if (entry.transition) {
      items.push(renderTransition(entry.transition, `${entry.scene.id}-transition`));
    }
  }

  return (
    <div ref={backdropRef}>
      <AbsoluteFill className={styles.backdrop}>
        <TransitionSeries>{items}</TransitionSeries>
        <Audio src={staticFile(project.music.file)} volume={musicVolume} />
      </AbsoluteFill>
    </div>
  );
};
