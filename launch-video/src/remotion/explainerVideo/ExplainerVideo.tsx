import React from "react";
import { Audio, Series, staticFile } from "remotion";
import { defaultProject } from "@/data/defaultProject";
import type { VideoScene } from "@/shared/types/project";
import { renderScene } from "../renderScene";

export type ExplainerVideoProps = {
  scenes: VideoScene[];
};

export const ExplainerVideo: React.FC<ExplainerVideoProps> = ({ scenes }) => {
  const items: React.ReactNode[] = [];
  for (const scene of scenes) {
    let voiceover: React.ReactNode = null;
    if (scene.voiceoverFile) {
      voiceover = <Audio src={staticFile(scene.voiceoverFile)} />;
    }
    items.push(
      <Series.Sequence key={scene.id} durationInFrames={scene.durationInFrames}>
        {renderScene(scene, defaultProject.brand)}
        {voiceover}
      </Series.Sequence>,
    );
  }
  return <Series>{items}</Series>;
};
