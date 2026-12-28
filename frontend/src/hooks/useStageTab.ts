"use client";

import { useState } from "react";
import { followedTab } from "@/lib/meeting/followedTab";
import type { StageTab } from "@/types/meeting/StageTab";
import type { SessionView } from "@/types/session/SessionView";

export function useStageTab(view: SessionView) {
  const [pinnedTab, setPinnedTab] = useState<StageTab | null>(null);
  const followed = followedTab(view);
  const tab = pinnedTab ?? followed;

  return { tab, isFollowing: tab === followed, choose: setPinnedTab, follow: () => setPinnedTab(null) };
}
