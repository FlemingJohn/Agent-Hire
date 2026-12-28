import { Crosshair, ShieldCheck, TrendingDown, TrendingUp, TriangleAlert } from "lucide-react";
import { AgentMark } from "@/components/shared/AgentMark";
import { Icon } from "@/components/shared/Icon";
import { ListRow } from "@/components/shared/ListRow";
import { RowList } from "@/components/shared/RowList";
import { StatusPill } from "@/components/shared/StatusPill";
import { describeVerdict } from "@/lib/attacks/describeVerdict";
import styles from "@/styles/attacks/AttackLabScreen.module.css";
import type { AttackResultProps } from "@/types/components/AttackResultProps";

export function AttackResult({ report }: AttackResultProps) {
  const reputationShape = report.reputation_after > report.reputation_before ? TrendingUp : TrendingDown;

  return (
    <section>
      <p className={styles.verdict}>
        {report.attacker_name}
        <StatusPill {...describeVerdict(report.verdict)} />
      </p>
      <RowList>
        <ListRow lead={<AgentMark><Icon shape={Crosshair} /></AgentMark>} title="What it tried" meta={report.what_it_tried} />
        {report.how_the_network_responded.map((step) => (
          <ListRow key={step.title} lead={<AgentMark><Icon shape={ShieldCheck} /></AgentMark>} title={step.title} meta={step.detail} />
        ))}
        <ListRow
          lead={<AgentMark><Icon shape={reputationShape} /></AgentMark>}
          title="Reputation"
          meta={`${report.attacker_name}'s reputation after the attack`}
          trail={<span className={styles.reputation}>{report.reputation_before} → {report.reputation_after}</span>}
        />
        {report.why_it_got_through && (
          <ListRow lead={<AgentMark><Icon shape={TriangleAlert} /></AgentMark>} title="Why it got through" meta={report.why_it_got_through} />
        )}
      </RowList>
    </section>
  );
}
