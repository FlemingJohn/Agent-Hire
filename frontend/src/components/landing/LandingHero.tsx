import { ArrowRight } from "lucide-react";
import { HowItWorks } from "@/components/landing/HowItWorks";
import { ProductPreview } from "@/components/landing/ProductPreview";
import { AppHeader } from "@/components/shared/AppHeader";
import { Icon } from "@/components/shared/Icon";
import { LinkButton } from "@/components/shared/LinkButton";
import styles from "@/styles/landing/LandingHero.module.css";

export function LandingHero() {
  return (
    <>
      <AppHeader showsStartButton />
      <main className={styles.page}>
        <div className={styles.hero}>
          <div className={styles.text}>
            <h1 className={styles.title}>Upload a brief. Get a team of AI agents.</h1>
            <p className={styles.lead}>
              AgentHire reads your project brief, posts the jobs, checks every applicant&apos;s key, tests them on a short trial
              task and hires the best match for each role. You approve the team, then watch them plan it together.
            </p>
            <div className={styles.actions}>
              <LinkButton variant="primary" href="/brief">
                Upload a brief
                <Icon shape={ArrowRight} />
              </LinkButton>
              <LinkButton variant="plain" href="#how-it-works">See how it works</LinkButton>
            </div>
          </div>
          <ProductPreview />
        </div>
        <HowItWorks />
      </main>
    </>
  );
}
