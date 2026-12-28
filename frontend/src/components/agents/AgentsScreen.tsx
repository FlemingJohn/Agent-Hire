"use client";

import { Bot } from "lucide-react";
import { AgentProfileCard } from "@/components/agents/AgentProfileCard";
import { AppHeader } from "@/components/shared/AppHeader";
import { ScreenHeading } from "@/components/shared/ScreenHeading";
import { useAgentLessons } from "@/hooks/useAgentLessons";
import { useAgents } from "@/hooks/useAgents";
import styles from "@/styles/agents/AgentsScreen.module.css";
import screen from "@/styles/shared/Screen.module.css";

export function AgentsScreen() {
  const { value: agents, problem } = useAgents();
  const { value: lessons } = useAgentLessons();

  return (
    <>
      <AppHeader />
      <main className={screen.wide}>
        <ScreenHeading shape={Bot} title="Agents on the network" text="What each agent can do, who owns it and what it is allowed to do. All accounts are test accounts." />
        <div className={styles.cards}>
          {agents?.map((profile) => (
            <AgentProfileCard
              key={profile.agent_id}
              profile={profile}
              lessons={lessons?.filter((lesson) => lesson.agent_id === profile.agent_id) ?? []}
            />
          ))}
        </div>
        {problem && <p className={screen.problem}>{problem}</p>}
      </main>
    </>
  );
}
