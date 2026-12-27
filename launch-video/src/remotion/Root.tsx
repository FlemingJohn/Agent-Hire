import React from "react";
import { Composition } from "remotion";
import {
  VIDEO_FPS,
  VIDEO_HEIGHT,
  VIDEO_WIDTH,
  countProjectFrames,
  defaultProject,
} from "@/data/defaultProject";
import { videoProjectSchema } from "@/shared/types/project";
import type { VideoScene } from "@/shared/types/project";
import { attachVoiceover } from "./attachVoiceover";
import { FullVideo } from "./FullVideo";

const SceneEntry: React.FC<{ scene: VideoScene }> = ({ scene }) => {
  return (
    <FullVideo
      {...defaultProject}
      scenes={[{ ...scene, voiceoverFile: undefined }]}
    />
  );
};

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="FullVideo"
        component={FullVideo}
        schema={videoProjectSchema}
        defaultProps={defaultProject}
        durationInFrames={countProjectFrames(defaultProject.scenes)}
        fps={VIDEO_FPS}
        width={VIDEO_WIDTH}
        height={VIDEO_HEIGHT}
        calculateMetadata={async ({ props }) => {
          const project = await attachVoiceover(props);
          return {
            props: project,
            durationInFrames: countProjectFrames(project.scenes),
            fps: project.fps,
            width: project.width,
            height: project.height,
          };
        }}
      />

      {defaultProject.scenes.map((scene) => (
        <Composition
          key={scene.id}
          id={scene.id}
          component={SceneEntry}
          defaultProps={{ scene }}
          durationInFrames={scene.durationInFrames}
          fps={VIDEO_FPS}
          width={VIDEO_WIDTH}
          height={VIDEO_HEIGHT}
        />
      ))}
    </>
  );
};
