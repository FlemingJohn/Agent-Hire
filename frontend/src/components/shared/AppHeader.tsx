import { Bot, ShieldAlert } from "lucide-react";
import { Icon } from "@/components/shared/Icon";
import { LinkButton } from "@/components/shared/LinkButton";
import { Logo } from "@/components/shared/Logo";
import { NavLink } from "@/components/shared/NavLink";
import { PracticeBadge } from "@/components/shared/PracticeBadge";
import { StepTrail } from "@/components/shared/StepTrail";
import styles from "@/styles/shared/AppHeader.module.css";
import type { AppHeaderProps } from "@/types/components/AppHeaderProps";

export function AppHeader({ currentStep, showsStartButton = false }: AppHeaderProps) {
  return (
    <header className={styles.header}>
      <div className={styles.start}>
        <Logo />
        <PracticeBadge />
      </div>
      {currentStep && <StepTrail currentStep={currentStep} />}
      <nav className={styles.links} aria-label="Pages">
        <NavLink href="/agents">
          <Icon shape={Bot} />
          Agents
        </NavLink>
        <NavLink href="/attacks">
          <Icon shape={ShieldAlert} />
          Attack lab
        </NavLink>
        {showsStartButton && (
          <span className={styles.startButton}>
            <LinkButton variant="small" href="/brief">Upload a brief</LinkButton>
          </span>
        )}
      </nav>
    </header>
  );
}
