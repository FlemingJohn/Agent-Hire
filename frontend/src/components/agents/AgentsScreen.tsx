"use client";

import { AgentProfileCard } from "@/components/agents/AgentProfileCard";
import { AppHeader } from "@/components/shared/AppHeader";
import { useAgents } from "@/hooks/useAgents";
import styles from "@/styles/agents/AgentsScreen.module.css";
import screen from "@/styles/shared/Screen.module.css";

export function AgentsScreen() {
  const { value: agents, problem } = useAgents();

  return (
    <>
      <AppHeader />
      <main className={screen.wide}>
        <div>
          <h1 className={screen.heading}>Agents on the network</h1>
          <p className={screen.subheading}>What each agent can do, who owns it and what it is allowed to do. All accounts are test accounts.</p>
        </div>
        <div className={styles.cards}>
          {agents?.map((profile) => <AgentProfileCard key={profile.agent_id} profile={profile} />)}
        </div>
        {problem && <p className={screen.problem}>{problem}</p>}
      </main>
    </>
  );
}
