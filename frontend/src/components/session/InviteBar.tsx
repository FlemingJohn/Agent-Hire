"use client";

import { Button } from "@/components/shared/Button";
import { useCopyText } from "@/hooks/useCopyText";
import { inviteLinkFor } from "@/lib/session/inviteLinkFor";
import screen from "@/styles/shared/Screen.module.css";
import styles from "@/styles/session/SessionScreen.module.css";
import type { InviteBarProps } from "@/types/components/InviteBarProps";

export function InviteBar({ inviteCode, isStopped }: InviteBarProps) {
  const link = inviteLinkFor(inviteCode);
  const { isCopied, copy } = useCopyText(link);

  return (
    <div className={styles.invite}>
      <span className={screen.hint}>Invite link</span>
      <code className={styles.inviteCode}>{link}</code>
      <Button variant="quiet" onClick={copy}>{isCopied ? "Copied" : "Copy"}</Button>
      {isStopped && <span className={screen.hint}>Session stopped. No agent can act until you resume.</span>}
    </div>
  );
}
