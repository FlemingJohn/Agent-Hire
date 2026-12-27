"use client";

import { useState } from "react";
import { ActivityPane } from "@/components/session/ActivityPane";
import { AgentTiles } from "@/components/session/AgentTiles";
import { InviteBar } from "@/components/session/InviteBar";
import { VoiceRoom } from "@/components/session/VoiceRoom";
import { Whiteboard } from "@/components/session/Whiteboard";
import { AppHeader } from "@/components/shared/AppHeader";
import { Button } from "@/components/shared/Button";
import { useActivity } from "@/hooks/useActivity";
import { useHiringProgress } from "@/hooks/useHiringProgress";
import { useSessionJoin } from "@/hooks/useSessionJoin";
import { useSessionView } from "@/hooks/useSessionView";
import { useStopSwitch } from "@/hooks/useStopSwitch";
import screen from "@/styles/shared/Screen.module.css";
import styles from "@/styles/session/SessionScreen.module.css";
import type { SessionScreenProps } from "@/types/components/SessionScreenProps";
import type { SessionPanel } from "@/types/session/SessionPanel";

export function SessionScreen({ projectId, inviteCode }: SessionScreenProps) {
  const { join, problem } = useSessionJoin(projectId, inviteCode);
  const { value: view } = useSessionView(projectId);
  const { value: progress } = useHiringProgress(projectId);
  const { value: activity } = useActivity(projectId);
  const stopSwitch = useStopSwitch(projectId);
  const [panel, setPanel] = useState<SessionPanel>("whiteboard");
  const speaker = progress?.team.find((member) => member.agent_id === view?.speaking_agent_id);

  return (
    <>
      <AppHeader currentStep="session" />
      <main className={screen.wide}>
        <div className={styles.top}>
          <div>
            <h1 className={screen.heading}>Kickoff session</h1>
            <p className={screen.subheading}>
              {view?.project_name ?? "Loading"} · {progress?.team.length ?? 0} agents {view?.finished ? "finished" : "live"}
            </p>
          </div>
          <Button variant="primary" isDisabled={!view || view.finished || stopSwitch.isBusy} onClick={() => view && stopSwitch.toggle(view.stopped)}>
            {view?.stopped ? "Resume session" : "Stop session"}
          </Button>
        </div>
        {view && <InviteBar inviteCode={view.invite_code} isStopped={view.stopped} />}
        <VoiceRoom join={join} />
        {problem && <p className={screen.problem}>{problem}</p>}
        {view && (
          <div className={styles.layout}>
            <AgentTiles team={progress?.team ?? []} view={view} />
            <div className={styles.screenFrame}>
              <div className={styles.screenTop}>
                <span>{speaker ? `${speaker.name} is speaking` : view.finished ? "Meeting finished" : "Shared whiteboard"}</span>
                <div className={styles.tabs}>
                  <button type="button" className={panel === "whiteboard" ? styles.chosenTab : styles.tab} onClick={() => setPanel("whiteboard")}>Whiteboard</button>
                  <button type="button" className={panel === "activity" ? styles.chosenTab : styles.tab} onClick={() => setPanel("activity")}>Activity</button>
                </div>
              </div>
              {panel === "whiteboard" ? <Whiteboard view={view} /> : <ActivityPane records={activity ?? []} />}
            </div>
          </div>
        )}
      </main>
    </>
  );
}
