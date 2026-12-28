import React from "react";
import { AbsoluteFill } from "remotion";
import { ExplainerHeader } from "@/shared/components/explainerHeader/ExplainerHeader";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import type { ArchitectureExplainerProps } from "./ArchitectureExplainer.interface";
import styles from "./ArchitectureExplainer.module.css";
import { LayerPanel } from "./components/layerPanel/LayerPanel";
import { SolutionStation } from "./components/solutionStation/SolutionStation";
import { StepRail } from "./components/stepRail/StepRail";
import { StopBadge } from "./components/stopBadge/StopBadge";
import { panelLeft, panelWidth, stationCenterX, stepReachedFrame } from "./stationLayout";
import { panelDelay, useArchitectureExplainer } from "./useArchitectureExplainer";

export const ArchitectureExplainer: React.FC<ArchitectureExplainerProps> = ({
  brand,
  label,
  title,
  steps,
  layers,
  stopLabel,
}) => {
  const motion = useArchitectureExplainer(steps.length);

  const screenRef = useCssVariables<HTMLDivElement>({
    "--bg-color": brand.backgroundColor,
  });

  let activeLayer = -1;
  let activeComponent = -1;
  if (motion.currentStep >= 0 && !motion.isFlowFinished) {
    activeLayer = steps[motion.currentStep].layerIndex;
    activeComponent = steps[motion.currentStep].componentIndex;
  }

  const stations: React.ReactNode[] = [];
  for (let index = 0; index < steps.length; index += 1) {
    stations.push(
      <SolutionStation
        key={steps[index].name}
        step={steps[index]}
        number={index + 1}
        centerX={stationCenterX(index, steps.length)}
        reachedFrame={stepReachedFrame(index)}
      />,
    );
  }

  const panels: React.ReactNode[] = [];
  for (let index = 0; index < layers.length; index += 1) {
    let componentIndex = -1;
    if (index === activeLayer) {
      componentIndex = activeComponent;
    }
    panels.push(
      <LayerPanel
        key={layers[index].folder}
        layer={layers[index]}
        layerIndex={index}
        left={panelLeft(index, layers.length)}
        width={panelWidth(layers.length)}
        delayFrames={panelDelay(index)}
        activeComponentIndex={componentIndex}
        activeStepNumber={motion.currentStep + 1}
      />,
    );
  }

  return (
    <div ref={screenRef}>
      <AbsoluteFill className={styles.screen}>
        <ExplainerHeader
          label={label}
          title={title}
          opacity={motion.header.opacity}
          offsetY={motion.header.offsetY}
        />
        <StepRail
          frame={motion.frame}
          stepCount={steps.length}
          tokenX={motion.tokenX}
          hasStarted={motion.currentStep >= 0}
          isFlowFinished={motion.isFlowFinished}
          panelCount={layers.length}
        />
        {stations}
        {panels}
        <StopBadge
          label={stopLabel}
          opacity={motion.stop.opacity}
          scale={0.85 + 0.15 * motion.stop.progress}
        />
      </AbsoluteFill>
    </div>
  );
};
