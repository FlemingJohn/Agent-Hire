"use client";

import { LiveKitRoom, RoomAudioRenderer, StartAudio, TrackToggle } from "@livekit/components-react";
import { Track } from "livekit-client";
import styles from "@/styles/session/SessionScreen.module.css";
import type { VoiceRoomProps } from "@/types/components/VoiceRoomProps";

export function VoiceRoom({ join }: VoiceRoomProps) {
  if (!join) return <p className={styles.voice}>Joining the room</p>;
  if (!join.voice_enabled) {
    return <p className={styles.voice}>Voice is off. Add the LiveKit and Gnani keys to hear the agents speak.</p>;
  }

  return (
    <LiveKitRoom serverUrl={join.livekit_url} token={join.token} connect audio={false} video={false}>
      <div className={styles.voice}>
        <span>Live in the room</span>
        <StartAudio label="Turn on sound" />
        <TrackToggle source={Track.Source.Microphone}>Talk to Atlas</TrackToggle>
      </div>
      <RoomAudioRenderer />
    </LiveKitRoom>
  );
}
