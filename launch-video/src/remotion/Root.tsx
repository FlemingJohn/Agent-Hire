import React from "react";
import { Composition } from "remotion";
import {
  VIDEO_FPS,
  VIDEO_HEIGHT,
  VIDEO_WIDTH,
  defaultProject,
} from "@/data/defaultProject";
import { explainerScenes, requirementsScene } from "@/data/explainerProject";
import musicBeats from "@/data/musicBeats.json";
import { videoProjectSchema } from "@/shared/types/project";
import type { VideoProject, VideoScene } from "@/shared/types/project";
import { attachVoiceover } from "./attachVoiceover";
import { countExplainerFrames } from "./explainerVideo/countExplainerFrames";
import { attachExplainerVoiceover } from "./explainerVideo/attachExplainerVoiceover";
import { ExplainerVideo } from "./explainerVideo/ExplainerVideo";
import type { ExplainerVideoProps } from "./explainerVideo/ExplainerVideo";
import { FullVideo } from "./FullVideo";
import { renderScene } from "./renderScene";
import { countMusicFrames } from "./timeline/countMusicFrames";

const SceneEntry: React.FC<{ scene: VideoScene }> = ({ scene }) => {
  return <>{renderScene(scene, defaultProject.brand)}</>;
};

async function calculateExplainerMetadata({ props }: { props: ExplainerVideoProps }) {
  const scenes = await attachExplainerVoiceover(props.scenes);
  return { props: { scenes } };
}

async function calculateFullVideoMetadata({ props }: { props: VideoProject }) {
  const project = await attachVoiceover(props);
  return {
    props: project,
    durationInFrames: countMusicFrames(musicBeats, project.fps),
    fps: project.fps,
    width: project.width,
    height: project.height,
  };
}

export const RemotionRoot: React.FC = () => {
  const musicFrames = countMusicFrames(musicBeats, VIDEO_FPS);

  const sceneCompositions: React.ReactNode[] = [];
  const allScenes = [...defaultProject.scenes, ...explainerScenes, requirementsScene];
  for (const scene of allScenes) {
    sceneCompositions.push(
      <Composition
        key={scene.id}
        id={scene.id}
        component={SceneEntry}
        defaultProps={{ scene }}
        durationInFrames={scene.durationInFrames}
        fps={VIDEO_FPS}
        width={VIDEO_WIDTH}
        height={VIDEO_HEIGHT}
      />,
    );
  }

  return (
    <>
      <Composition
        id="FullVideo"
        component={FullVideo}
        schema={videoProjectSchema}
        defaultProps={defaultProject}
        durationInFrames={musicFrames}
        fps={VIDEO_FPS}
        width={VIDEO_WIDTH}
        height={VIDEO_HEIGHT}
        calculateMetadata={calculateFullVideoMetadata}
      />
      <Composition
        id="Explainers"
        component={ExplainerVideo}
        defaultProps={{ scenes: explainerScenes }}
        calculateMetadata={calculateExplainerMetadata}
        durationInFrames={countExplainerFrames()}
        fps={VIDEO_FPS}
        width={VIDEO_WIDTH}
        height={VIDEO_HEIGHT}
      />
      {sceneCompositions}
    </>
  );
};
