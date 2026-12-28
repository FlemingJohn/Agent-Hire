import React from "react";
import { LineIcon } from "@/shared/components/lineIcon/LineIcon";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { useEnterProgress } from "@/shared/hooks/useEnterProgress";
import { BotFigure } from "./BotFigure";
import type { DiagramNodeProps } from "./DiagramNode.interface";
import styles from "./DiagramNode.module.css";
import { PersonFigure } from "./PersonFigure";

export const DiagramNode: React.FC<DiagramNodeProps> = ({ node }) => {
  const enter = useEnterProgress(node.delayFrames);

  const nodeRef = useCssVariables<HTMLDivElement>({
    "--node-top": `${node.y - 42}px`,
    "--node-left": `${node.x - 95}px`,
    "--node-opacity": String(enter.opacity),
    "--node-scale": String(0.7 + 0.3 * enter.progress),
  });

  let figure: React.ReactNode = (
    <div className={styles.tile}>
      <LineIcon name={node.icon} size={40} />
    </div>
  );
  if (node.kind === "person") {
    figure = <PersonFigure />;
  }
  if (node.kind === "bot") {
    figure = <BotFigure />;
  }

  return (
    <div ref={nodeRef} className={styles.node}>
      {figure}
      <div className={styles.label}>{node.label}</div>
    </div>
  );
};
