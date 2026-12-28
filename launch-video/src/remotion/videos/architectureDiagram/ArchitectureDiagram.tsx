import React from "react";
import { AbsoluteFill } from "remotion";
import { ExplainerHeader } from "@/shared/components/explainerHeader/ExplainerHeader";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { useEnterProgress } from "@/shared/hooks/useEnterProgress";
import type { ArchitectureDiagramProps } from "./ArchitectureDiagram.interface";
import styles from "./ArchitectureDiagram.module.css";
import { DiagramEdges } from "./components/diagramEdges/DiagramEdges";
import { DiagramGroup } from "./components/diagramGroup/DiagramGroup";
import { DiagramNode } from "./components/diagramNode/DiagramNode";

export const ArchitectureDiagram: React.FC<ArchitectureDiagramProps> = ({
  brand,
  label,
  title,
  groups,
  nodes,
  edges,
  pulsePath,
}) => {
  const header = useEnterProgress(0);

  const screenRef = useCssVariables<HTMLDivElement>({
    "--bg-color": brand.backgroundColor,
  });

  const groupItems: React.ReactNode[] = [];
  for (let index = 0; index < groups.length; index += 1) {
    groupItems.push(<DiagramGroup key={groups[index].label} group={groups[index]} />);
  }

  const nodeItems: React.ReactNode[] = [];
  for (let index = 0; index < nodes.length; index += 1) {
    nodeItems.push(<DiagramNode key={nodes[index].label} node={nodes[index]} />);
  }

  return (
    <div ref={screenRef}>
      <AbsoluteFill className={styles.screen}>
        <ExplainerHeader label={label} title={title} opacity={header.opacity} offsetY={header.offsetY} />
        {groupItems}
        <DiagramEdges edges={edges} pulsePath={pulsePath} />
        {nodeItems}
      </AbsoluteFill>
    </div>
  );
};
