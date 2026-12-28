"use client";

import { Activity, Captions, MessageSquareText, MicOff, Pause, PhoneOff, Play, Users } from "lucide-react";
import Link from "next/link";
import { ControlButton } from "@/components/meeting/ControlButton";
import { LiveMicrophone } from "@/components/meeting/LiveMicrophone";
import { Icon } from "@/components/shared/Icon";
import { useClockTime } from "@/hooks/useClockTime";
import styles from "@/styles/meeting/ControlBar.module.css";
import type { ControlBarProps } from "@/types/components/ControlBarProps";
import type { SidePanelKind } from "@/types/meeting/SidePanelKind";

export function ControlBar(props: ControlBarProps) {
  const { view, isVoiceEnabled, areCaptionsShown, sidePanel, onChooseSidePanel } = props;
  const clockTime = useClockTime();
  const toggle = (panel: SidePanelKind) => onChooseSidePanel(sidePanel === panel ? "none" : panel);

  return (
    <div className={styles.bar}>
      <span className={styles.meta}>
        {clockTime}
        <span className={styles.metaSecondary}>{view.invite_code}</span>
      </span>
      <div className={styles.center}>
        {isVoiceEnabled ? (
          <LiveMicrophone />
        ) : (
          <ControlButton shape={MicOff} label="Voice is off for this meeting, so follow the captions" isDisabled onClick={() => null} />
        )}
        <ControlButton shape={Captions} label={areCaptionsShown ? "Hide captions" : "Show captions"} isActive={areCaptionsShown} onClick={props.onToggleCaptions} />
        {!view.finished && (
          <ControlButton
            shape={view.stopped ? Play : Pause}
            label={view.stopped ? "Resume the agents" : "Stop every agent"}
            text={view.stopped ? "Resume agents" : "Stop agents"}
            isActive={view.stopped}
            isDisabled={props.isStopBusy}
            onClick={props.onToggleStop}
          />
        )}
        <Link className={`${styles.button} ${styles.danger}`} href="/" aria-label="Leave the meeting" title="Leave the meeting">
          <Icon shape={PhoneOff} />
        </Link>
      </div>
      <div className={styles.side}>
        <ControlButton shape={Users} label="People in the meeting" text="People" isActive={sidePanel === "people"} onClick={() => toggle("people")} />
        <ControlButton shape={MessageSquareText} label="Everything said so far" text="Transcript" isActive={sidePanel === "transcript"} onClick={() => toggle("transcript")} />
        <ControlButton shape={Activity} label="What the agents did and why" text="Activity" isActive={sidePanel === "activity"} onClick={() => toggle("activity")} />
      </div>
    </div>
  );
}
