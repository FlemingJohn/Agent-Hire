import React from "react";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { useEnterProgress } from "@/shared/hooks/useEnterProgress";
import { PANEL_HEIGHT, PANEL_TOP } from "../../stationLayout";
import { componentDelay } from "../../useArchitectureExplainer";
import { ComponentRow } from "../componentRow/ComponentRow";
import type { LayerPanelProps } from "./LayerPanel.interface";
import styles from "./LayerPanel.module.css";

export const LayerPanel: React.FC<LayerPanelProps> = ({
  layer,
  layerIndex,
  left,
  width,
  delayFrames,
  activeComponentIndex,
  activeStepNumber,
}) => {
  const enter = useEnterProgress(delayFrames);

  const panelRef = useCssVariables<HTMLDivElement>({
    "--panel-top": `${PANEL_TOP}px`,
    "--panel-left": `${left}px`,
    "--panel-width": `${width}px`,
    "--panel-height": `${PANEL_HEIGHT}px`,
    "--panel-opacity": String(enter.opacity),
    "--panel-offset-y": `${enter.offsetY}px`,
  });

  const rows: React.ReactNode[] = [];
  for (let index = 0; index < layer.components.length; index += 1) {
    let stepNumber = 0;
    if (index === activeComponentIndex) {
      stepNumber = activeStepNumber;
    }
    rows.push(
      <ComponentRow
        key={layer.components[index].name}
        component={layer.components[index]}
        delayFrames={componentDelay(layerIndex, index)}
        activeStepNumber={stepNumber}
      />,
    );
  }

  return (
    <div ref={panelRef} className={styles.panel}>
      <div className={styles.header}>
        <div className={styles.folder}>{layer.folder}</div>
        <div className={styles.tech}>{layer.tech}</div>
      </div>
      {rows}
    </div>
  );
};
