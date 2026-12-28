import React from "react";
import { AbsoluteFill } from "remotion";
import { ExplainerHeader } from "@/shared/components/explainerHeader/ExplainerHeader";
import { useCssVariables } from "@/shared/hooks/useCssVariables";
import { AskChip } from "./components/askChip/AskChip";
import { ProblemCard } from "./components/problemCard/ProblemCard";
import type { ProblemExplainerProps } from "./ProblemExplainer.interface";
import styles from "./ProblemExplainer.module.css";
import { askDelay, cardDelay, useProblemExplainer } from "./useProblemExplainer";

export const ProblemExplainer: React.FC<ProblemExplainerProps> = ({
  brand,
  label,
  title,
  cards,
  asksLabel,
  asks,
  source,
}) => {
  const motion = useProblemExplainer();

  const screenRef = useCssVariables<HTMLDivElement>({
    "--bg-color": brand.backgroundColor,
    "--asks-opacity": String(motion.asks.opacity),
  });

  const cardItems: React.ReactNode[] = [];
  for (let index = 0; index < cards.length; index += 1) {
    cardItems.push(
      <ProblemCard key={cards[index].question} card={cards[index]} delayFrames={cardDelay(index)} />,
    );
  }

  const askItems: React.ReactNode[] = [];
  for (let index = 0; index < asks.length; index += 1) {
    askItems.push(
      <AskChip key={asks[index].text} ask={asks[index]} delayFrames={askDelay(index)} />,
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
        <div className={styles.body}>
          <div className={styles.cards}>{cardItems}</div>
          <div className={styles.asks}>
            <div className={styles.asksLabel}>{asksLabel}</div>
            <div className={styles.askRow}>{askItems}</div>
          </div>
          <div className={styles.source}>{source}</div>
        </div>
      </AbsoluteFill>
    </div>
  );
};
