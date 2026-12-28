import Link from "next/link";
import styles from "@/styles/shared/AppHeader.module.css";

export function Logo() {
  return (
    <Link className={styles.logo} href="/">
      <span className={styles.logoMark}>
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
          <circle cx="6" cy="6" r="2.5" />
          <circle cx="18" cy="6" r="2.5" />
          <circle cx="12" cy="18" r="2.5" />
          <path d="M8 7l2.5 9M16 7l-2.5 9M8.5 6h7" />
        </svg>
      </span>
      AgentHire
    </Link>
  );
}
