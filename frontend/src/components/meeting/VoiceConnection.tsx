"use client";

import { LiveKitRoom, RoomAudioRenderer } from "@livekit/components-react";
import type { VoiceConnectionProps } from "@/types/components/VoiceConnectionProps";

export function VoiceConnection({ join, children }: VoiceConnectionProps) {
  if (!join?.voice_enabled) return <>{children}</>;

  return (
    <LiveKitRoom serverUrl={join.livekit_url} token={join.token} connect audio={false} video={false}>
      {children}
      <RoomAudioRenderer />
    </LiveKitRoom>
  );
}
