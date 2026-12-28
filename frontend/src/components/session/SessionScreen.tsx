"use client";

import { useState } from "react";
import { CaptionBar } from "@/components/meeting/CaptionBar";
import { ControlBar } from "@/components/meeting/ControlBar";
import { MeetingStage } from "@/components/meeting/MeetingStage";
import { MeetingTopBar } from "@/components/meeting/MeetingTopBar";
import { ParticipantStrip } from "@/components/meeting/ParticipantStrip";
import { SidePanel } from "@/components/meeting/SidePanel";
import { VoiceConnection } from "@/components/meeting/VoiceConnection";
import { useActivity } from "@/hooks/useActivity";
import { useCaptions } from "@/hooks/useCaptions";
import { useHiringProgress } from "@/hooks/useHiringProgress";
import { useSessionJoin } from "@/hooks/useSessionJoin";
import { useSessionView } from "@/hooks/useSessionView";
import { useStayAwake } from "@/hooks/useStayAwake";
import { useStopSwitch } from "@/hooks/useStopSwitch";
import styles from "@/styles/meeting/MeetingRoom.module.css";
import type { SessionScreenProps } from "@/types/components/SessionScreenProps";
import type { SidePanelKind } from "@/types/meeting/SidePanelKind";

export function SessionScreen({ projectId, inviteCode }: SessionScreenProps) {
  const { join, problem } = useSessionJoin(projectId, inviteCode);
  const { value: view } = useSessionView(projectId);
  const { value: progress } = useHiringProgress(projectId);
  const { value: activity } = useActivity(projectId);
  const stopSwitch = useStopSwitch(projectId);
  const [areCaptionsShown, setAreCaptionsShown] = useState(true);
  const [sidePanel, setSidePanel] = useState<SidePanelKind>("none");
  const captions = useCaptions(view?.turns, Boolean(join?.voice_enabled));
  const team = progress?.team ?? [];
  useStayAwake(projectId, view !== null && !view.finished);

  if (!view) {
    return (
      <main className={styles.room}>
        <p className={styles.problem}>{problem || "Joining the meeting"}</p>
      </main>
    );
  }

  return (
    <VoiceConnection join={join}>
      <main className={styles.room}>
        <MeetingTopBar view={view} />
        <div className={styles.body}>
          <MeetingStage view={view} isPanelOpen={sidePanel !== "none"} />
          {sidePanel === "none" && <ParticipantStrip team={team} view={view} captions={captions} />}
          <SidePanel kind={sidePanel} view={view} team={team} activity={activity ?? []} onClose={() => setSidePanel("none")} />
        </div>
        <div className={styles.footer}>
          <CaptionBar latestTurn={captions.turn} isShown={areCaptionsShown} isWaitingForAgents={view.waiting_for_agents && !view.stopped} />
          <ControlBar
            view={view}
            isVoiceEnabled={Boolean(join?.voice_enabled)}
            areCaptionsShown={areCaptionsShown}
            sidePanel={sidePanel}
            isStopBusy={stopSwitch.isBusy}
            onToggleCaptions={() => setAreCaptionsShown(!areCaptionsShown)}
            onToggleStop={() => stopSwitch.toggle(view.stopped)}
            onChooseSidePanel={setSidePanel}
          />
        </div>
        {problem && <p className={styles.problem}>{problem}</p>}
      </main>
    </VoiceConnection>
  );
}
