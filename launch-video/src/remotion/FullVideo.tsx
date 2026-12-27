import React from "react";
import { Audio, Series, staticFile } from "remotion";
import type { Brand, VideoProject, VideoScene } from "@/shared/types/project";
import { AgentTerminal } from "./videos/agentTerminal/AgentTerminal";
import { AiChecklist } from "./videos/aiChecklist/AiChecklist";
import { CallToAction } from "./videos/callToAction/CallToAction";
import { HeroShowcase } from "./videos/heroShowcase/HeroShowcase";
import { LogoUnfold } from "./videos/logoUnfold/LogoUnfold";
import { StatRoll } from "./videos/statRoll/StatRoll";
import { UiHover3D } from "./videos/uiHover3D/UiHover3D";
import { WordPulse } from "./videos/wordPulse/WordPulse";

function renderScene(scene: VideoScene, brand: Brand) {
  switch (scene.templateName) {
    case "logo-unfold":
      return <LogoUnfold brand={brand} {...scene.data} />;
    case "hero-showcase":
      return <HeroShowcase brand={brand} {...scene.data} />;
    case "word-pulse":
      return <WordPulse brand={brand} {...scene.data} />;
    case "3d-ui-hover":
      return <UiHover3D brand={brand} {...scene.data} />;
    case "agent-terminal":
      return <AgentTerminal brand={brand} {...scene.data} />;
    case "ai-checklist":
      return <AiChecklist brand={brand} {...scene.data} />;
    case "stat-roll":
      return <StatRoll brand={brand} {...scene.data} />;
    case "call-to-action":
      return <CallToAction brand={brand} {...scene.data} />;
  }
}

export const FullVideo: React.FC<VideoProject> = ({ brand, scenes }) => {
  return (
    <Series>
      {scenes.map((scene) => (
        <Series.Sequence
          key={scene.id}
          durationInFrames={scene.durationInFrames}
        >
          {renderScene(scene, brand)}
          {scene.voiceoverFile ? (
            <Audio src={staticFile(scene.voiceoverFile)} />
          ) : null}
        </Series.Sequence>
      ))}
    </Series>
  );
};
