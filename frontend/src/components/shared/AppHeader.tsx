import Link from "next/link";
import { LinkButton } from "@/components/shared/LinkButton";
import { Logo } from "@/components/shared/Logo";
import { RehearsalBadge } from "@/components/shared/RehearsalBadge";
import { StepTrail } from "@/components/shared/StepTrail";
import styles from "@/styles/shared/AppHeader.module.css";
import type { AppHeaderProps } from "@/types/components/AppHeaderProps";

export function AppHeader({ currentStep, showsStartButton = false }: AppHeaderProps) {
  return (
    <header className={styles.header}>
      <Logo />
      {currentStep && <StepTrail currentStep={currentStep} />}
      <nav className={styles.links}>
        <RehearsalBadge />
        <Link className={styles.link} href="/agents">Agents</Link>
        <Link className={styles.link} href="/attacks">Attack lab</Link>
        {showsStartButton && <LinkButton variant="small" href="/brief">Upload a brief</LinkButton>}
      </nav>
    </header>
  );
}
