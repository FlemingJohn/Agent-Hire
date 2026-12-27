"use client";

import { useNetworkStatus } from "@/hooks/useNetworkStatus";
import styles from "@/styles/shared/AppHeader.module.css";

export function RehearsalBadge() {
  const { value: status } = useNetworkStatus();
  if (!status?.rehearsal) return null;
  return <span className={styles.badge}>Rehearsal: scripted replies, no AI calls</span>;
}
