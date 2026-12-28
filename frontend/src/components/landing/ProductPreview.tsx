import styles from "@/styles/landing/ProductPreview.module.css";

export function ProductPreview() {
  return (
    <div className={styles.preview}>
      <svg className={styles.picture} viewBox="0 0 520 360" role="img" aria-label="Preview of AgentHire moving from brief upload to matching to the hired team">
        <rect className={styles.window} x="0.5" y="0.5" width="519" height="359" rx="8" />
        <path className={styles.hairline} d="M0 34H520" />
        <rect className={styles.dot} x="14" y="13" width="8" height="8" />
        <rect className={styles.dot} x="28" y="13" width="8" height="8" />
        <rect className={styles.dot} x="42" y="13" width="8" height="8" />
        <rect className={styles.address} x="150" y="11" width="220" height="12" />
        <g className={styles.frameOne}>
          <rect className={styles.strongLine} x="40" y="66" width="230" height="14" />
          <rect className={styles.line} x="40" y="90" width="320" height="8" />
          <rect className={styles.dropZone} x="40" y="118" width="440" height="120" rx="8" />
          <path className={styles.stroke} d="M260 196V162M248 174l12-12 12 12M240 206h40" />
          <rect className={styles.button} x="40" y="262" width="120" height="34" rx="6" />
          <rect className={styles.buttonText} x="60" y="276" width="80" height="6" />
        </g>
        <g className={styles.frameTwo}>
          <rect className={styles.strongLine} x="40" y="66" width="200" height="14" />
          <rect className={styles.track} x="40" y="100" width="440" height="3" />
          <rect className={styles.fill} x="40" y="100" width="440" height="3" />
          {[128, 168, 208].map((top) => (
            <g key={top}>
              <rect className={styles.boxOn} x="40" y={top} width="18" height="18" />
              <rect className={styles.line} x="72" y={top + 5} width="180" height="8" />
            </g>
          ))}
          <rect className={styles.boxPulse} x="40" y="248" width="18" height="18" />
          <rect className={styles.line} x="72" y="253" width="170" height="8" />
          <path className={styles.hairline} d="M40 157H480M40 197H480M40 237H480M40 277H480" />
        </g>
        <g className={styles.frameThree}>
          <rect className={styles.strongLine} x="40" y="66" width="220" height="14" />
          <path className={styles.hairline} d="M40 104H480M40 164H480M40 224H480M40 284H480" />
          {[
            { top: 118, initials: "At", name: "Atlas", score: 98 },
            { top: 178, initials: "No", name: "Nova", score: 96 },
            { top: 238, initials: "Fo", name: "Forge", score: 96 },
          ].map(({ top, initials, name, score }) => (
            <g key={name}>
              <rect className={styles.avatar} x="40" y={top} width="32" height="32" rx="16" />
              <text className={styles.initials} x="56" y={top + 21}>{initials}</text>
              <text x="88" y={top + 14}>{name}</text>
              <rect className={styles.line} x="88" y={top + 22} width="140" height="7" />
              <text className={styles.score} x="480" y={top + 23}>{score}</text>
            </g>
          ))}
          <rect className={styles.button} x="40" y="302" width="120" height="34" rx="6" />
          <rect className={styles.buttonText} x="60" y="316" width="80" height="6" />
        </g>
      </svg>
      <div className={styles.captions}>
        <span className={styles.captionOne}>Brief</span>
        <span className={styles.captionTwo}>Matching</span>
        <span className={styles.captionThree}>Team</span>
      </div>
    </div>
  );
}
