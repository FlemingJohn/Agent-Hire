import { Icon } from "@/components/shared/Icon";
import { sampleBriefs } from "@/lib/hiring/sampleBriefs";
import styles from "@/styles/brief/BriefScreen.module.css";
import type { SampleBriefsProps } from "@/types/components/SampleBriefsProps";

export function SampleBriefs({ onChoose }: SampleBriefsProps) {
  return (
    <div className={styles.samples}>
      <span>Start from a sample</span>
      {sampleBriefs().map((sample) => (
        <button key={sample.projectName} type="button" className={styles.sample} onClick={() => onChoose(sample)}>
          <Icon shape={sample.shape} />
          {sample.projectName}
        </button>
      ))}
    </div>
  );
}
