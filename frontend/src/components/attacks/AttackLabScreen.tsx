"use client";

import { AttackResult } from "@/components/attacks/AttackResult";
import { AppHeader } from "@/components/shared/AppHeader";
import { Button } from "@/components/shared/Button";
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
        <div>
          <h1 className={screen.heading}>Attack lab</h1>
          <p className={screen.subheading}>
            Run an attack with test accounts on a fresh copy of the network and see what it does. Each run starts from the same made-up data.
          </p>
        </div>
        <div className={styles.choices}>
          {attackChoices().map((choice) => (
            <Button key={choice.kind} variant={lab.chosen === choice.kind ? "primary" : "plain"} isDisabled={lab.isRunning} onClick={() => lab.run(choice.kind)}>
              {choice.label}
            </Button>
          ))}
        </div>
        {lab.report ? <AttackResult report={lab.report} /> : <p className={screen.hint}>Pick an attack to run it.</p>}
        {lab.problem && <p className={screen.problem}>{lab.problem}</p>}
      </main>
    </>
  );
}
