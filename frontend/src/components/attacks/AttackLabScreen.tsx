"use client";

import { ShieldAlert } from "lucide-react";
import { AttackChoiceCard } from "@/components/attacks/AttackChoiceCard";
import { AttackResult } from "@/components/attacks/AttackResult";
import { AppHeader } from "@/components/shared/AppHeader";
import { ScreenHeading } from "@/components/shared/ScreenHeading";
import { useAttackLab } from "@/hooks/useAttackLab";
import { attackChoices } from "@/lib/attacks/attackChoices";
import styles from "@/styles/attacks/AttackLabScreen.module.css";
import screen from "@/styles/shared/Screen.module.css";

export function AttackLabScreen() {
  const lab = useAttackLab();

  return (
    <>
      <AppHeader />
      <main className={screen.screen}>
        <ScreenHeading
          shape={ShieldAlert}
          title="Attack lab"
          text="Run an attack on a fresh copy of the network, with test accounts and made-up data, and see how it responds."
        />
        <div className={styles.choices}>
          {attackChoices().map((choice) => (
            <AttackChoiceCard key={choice.kind} choice={choice} isChosen={lab.chosen === choice.kind} isDisabled={lab.isRunning} onRun={() => lab.run(choice.kind)} />
          ))}
        </div>
        {lab.report ? <AttackResult report={lab.report} /> : <p className={screen.hint}>Pick an attack to run it.</p>}
        {lab.problem && <p className={screen.problem}>{lab.problem}</p>}
      </main>
    </>
  );
}
