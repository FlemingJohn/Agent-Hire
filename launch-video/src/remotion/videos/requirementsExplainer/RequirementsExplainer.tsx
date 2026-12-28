import React from "react";
import { AbsoluteFill } from "remotion";
import { ExplainerHeader } from "@/shared/components/explainerHeader/ExplainerHeader";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { RequirementRow } from "./components/requirementRow/RequirementRow";
import type { RequirementsExplainerProps } from "./RequirementsExplainer.interface";
import styles from "./RequirementsExplainer.module.css";
import { rowDelay, useRequirementsExplainer } from "./useRequirementsExplainer";

export const RequirementsExplainer: React.FC<RequirementsExplainerProps> = ({
  brand,
  label,
  title,
  rows,
}) => {
  const motion = useRequirementsExplainer();

  const screenRef = useCssVariables<HTMLDivElement>({
    "--bg-color": brand.backgroundColor,
  });

  const rowItems: React.ReactNode[] = [];
  for (let index = 0; index < rows.length; index += 1) {
    rowItems.push(
      <RequirementRow key={rows[index].asks} row={rows[index]} delayFrames={rowDelay(index)} />,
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
        <div className={styles.table}>
          <div className={styles.headings}>
            <span>The brief asks</span>
            <span>AgentHire answers</span>
            <span />
          </div>
          {rowItems}
        </div>
      </AbsoluteFill>
    </div>
  );
};
