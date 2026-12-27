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
          <ControlButton shape={MicOff} label="Voice is off until the LiveKit and Gnani keys are set" isDisabled onClick={() => null} />
        )}
        <ControlButton shape={Captions} label={areCaptionsShown ? "Hide captions" : "Show captions"} look={areCaptionsShown ? "active" : "button"} onClick={props.onToggleCaptions} />
        {!view.finished && (
          <button type="button" className={view.stopped ? styles.wide : styles.wideDanger} disabled={props.isStopBusy} onClick={props.onToggleStop}>
            <Icon shape={view.stopped ? Play : Pause} />
            {view.stopped ? "Resume agents" : "Stop agents"}
          </button>
        )}
        <Link className={styles.danger} href="/" aria-label="Leave the meeting" title="Leave the meeting">
          <Icon shape={PhoneOff} />
        </Link>
      </div>
      <div className={styles.side}>
        <ControlButton shape={Users} label="People" look={sidePanel === "people" ? "active" : "button"} onClick={() => toggle("people")} />
        <ControlButton shape={MessageSquareText} label="Transcript" look={sidePanel === "transcript" ? "active" : "button"} onClick={() => toggle("transcript")} />
        <ControlButton shape={Activity} label="What the agents did and why" look={sidePanel === "activity" ? "active" : "button"} onClick={() => toggle("activity")} />
      </div>
    </div>
  );
}
