import React from "react";
import { AbsoluteFill } from "remotion";
import { ExplainerHeader } from "@/shared/components/explainerHeader/ExplainerHeader";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { StackTile } from "./components/stackTile/StackTile";
import type { StackExplainerProps } from "./StackExplainer.interface";
import styles from "./StackExplainer.module.css";
import { tileDelay, useStackExplainer } from "./useStackExplainer";

export const StackExplainer: React.FC<StackExplainerProps> = ({
  brand,
  label,
  title,
  tiles,
}) => {
  const motion = useStackExplainer();

  const screenRef = useCssVariables<HTMLDivElement>({
    "--bg-color": brand.backgroundColor,
  });

  const tileItems: React.ReactNode[] = [];
  for (let index = 0; index < tiles.length; index += 1) {
    tileItems.push(
      <StackTile key={tiles[index].name} tile={tiles[index]} delayFrames={tileDelay(index)} />,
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
        <div className={styles.grid}>{tileItems}</div>
      </AbsoluteFill>
    </div>
  );
};
