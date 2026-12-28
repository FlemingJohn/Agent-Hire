import React from "react";
import type { Brand, VideoScene } from "@/shared/types/project";
import { AgentTerminal } from "./videos/agentTerminal/AgentTerminal";
import { AiChecklist } from "./videos/aiChecklist/AiChecklist";
import { ArchitectureDiagram } from "./videos/architectureDiagram/ArchitectureDiagram";
import { ArchitectureExplainer } from "./videos/architectureExplainer/ArchitectureExplainer";
import { CallToAction } from "./videos/callToAction/CallToAction";
import { HeroShowcase } from "./videos/heroShowcase/HeroShowcase";
import { LogoUnfold } from "./videos/logoUnfold/LogoUnfold";
import { ProblemExplainer } from "./videos/problemExplainer/ProblemExplainer";
import { RequirementsExplainer } from "./videos/requirementsExplainer/RequirementsExplainer";
import { StackExplainer } from "./videos/stackExplainer/StackExplainer";
import { StatRoll } from "./videos/statRoll/StatRoll";
import { UiHover3D } from "./videos/uiHover3D/UiHover3D";
import { WordPulse } from "./videos/wordPulse/WordPulse";

export function renderScene(scene: VideoScene, brand: Brand) {
  switch (scene.templateName) {
    case "problem-explainer":
      return <ProblemExplainer brand={brand} {...scene.data} />;
    case "architecture-diagram":
      return <ArchitectureDiagram brand={brand} {...scene.data} />;
    case "architecture-explainer":
      return <ArchitectureExplainer brand={brand} {...scene.data} />;
    case "stack-explainer":
      return <StackExplainer brand={brand} {...scene.data} />;
    case "requirements-explainer":
      return <RequirementsExplainer brand={brand} {...scene.data} />;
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
