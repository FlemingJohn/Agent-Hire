"use client";

import { StartAudio, TrackToggle } from "@livekit/components-react";
import { Track } from "livekit-client";
import styles from "@/styles/meeting/ControlBar.module.css";

export function LiveMicrophone() {
  return (
    <span className={styles.liveKit}>
      <TrackToggle source={Track.Source.Microphone}>Talk to Atlas</TrackToggle>
      <StartAudio label="Turn on sound" />
    </span>
  );
}
