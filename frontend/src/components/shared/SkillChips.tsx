import { Icon } from "@/components/shared/Icon";
import { skillShape } from "@/lib/hiring/skillShape";
import styles from "@/styles/shared/SkillChips.module.css";
import type { SkillChipsProps } from "@/types/components/SkillChipsProps";

export function SkillChips({ skills }: SkillChipsProps) {
  return (
    <ul className={styles.chips} aria-label="Skills">
      {skills.map((skill) => (
        <li key={skill} className={styles.chip}>
          <Icon shape={skillShape(skill)} />
          {skill}
        </li>
      ))}
    </ul>
  );
}
