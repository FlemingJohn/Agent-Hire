import { AgentMark } from "@/components/shared/AgentMark";
import { ListRow } from "@/components/shared/ListRow";
import { RowList } from "@/components/shared/RowList";
import { describeVerdict } from "@/lib/attacks/describeVerdict";
import styles from "@/styles/attacks/AttackLabScreen.module.css";
import type { AttackResultProps } from "@/types/components/AttackResultProps";

export function AttackResult({ report }: AttackResultProps) {
  const steps = report.how_the_network_responded;

  return (
    <section>
      <p className={styles.verdict}>
        {report.attacker_name}: {describeVerdict(report.verdict)}
      </p>
      <RowList>
        <ListRow lead={<AgentMark>1</AgentMark>} title="What it tried" meta={report.what_it_tried} />
        {steps.map((step, index) => (
          <ListRow key={step.title} lead={<AgentMark>{index + 2}</AgentMark>} title={step.title} meta={step.detail} />
        ))}
        <ListRow
          lead={<AgentMark>{steps.length + 2}</AgentMark>}
          title="Reputation"
          meta={`${report.attacker_name}'s reputation after the attack`}
          trail={<span className={styles.reputation}>{report.reputation_before} → {report.reputation_after}</span>}
        />
        {report.why_it_got_through && (
          <ListRow lead={<AgentMark>{steps.length + 3}</AgentMark>} title="Why it got through" meta={report.why_it_got_through} />
        )}
      </RowList>
    </section>
  );
}
