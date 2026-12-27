"use client";

import { useCopyText } from "@/hooks/useCopyText";
import { useNetworkStatus } from "@/hooks/useNetworkStatus";
import { inviteLinkFor } from "@/lib/session/inviteLinkFor";
import styles from "@/styles/meeting/MeetingTopBar.module.css";
import type { MeetingTopBarProps } from "@/types/components/MeetingTopBarProps";

export function MeetingTopBar({ view }: MeetingTopBarProps) {
  const { isCopied, copy } = useCopyText(inviteLinkFor(view.invite_code));
  const { value: status } = useNetworkStatus();
  const pill = view.finished ? styles.ended : view.stopped ? styles.stopped : styles.live;
  const pillText = view.finished ? "Ended" : view.stopped ? "Stopped" : "Live";

  return (
    <div className={styles.bar}>
      <div className={styles.title}>
        <span className={pill}>{pillText}</span>
        Kickoff · {view.project_name}
      </div>
      <div className={styles.chips}>
        {status?.rehearsal && <span className={styles.chip}>Rehearsal: scripted replies, no AI calls</span>}
        <span className={styles.chip}>{status?.voice_enabled ? "Voice on · LiveKit and Gnani" : "Voice off · add LiveKit and Gnani keys"}</span>
        <button type="button" className={styles.chipButton} onClick={copy}>
          {isCopied ? "Invite link copied" : `Copy invite link · ${view.invite_code}`}
        </button>
      </div>
    </div>
  );
}
