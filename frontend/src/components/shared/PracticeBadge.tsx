"use client";

import { FlaskConical } from "lucide-react";
import { Icon } from "@/components/shared/Icon";
import { useNetworkStatus } from "@/hooks/useNetworkStatus";
import styles from "@/styles/shared/AppHeader.module.css";

export function PracticeBadge() {
  const { value: status } = useNetworkStatus();
  if (!status?.rehearsal) return null;

  return (
    <span className={styles.badge} title="The agents read scripted replies. No AI is called.">
      <Icon shape={FlaskConical} />
      Practice mode
    </span>
  );
}
