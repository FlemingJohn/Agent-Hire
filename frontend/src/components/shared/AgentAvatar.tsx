import { Check } from "lucide-react";
import { Icon } from "@/components/shared/Icon";
import { avatarColor } from "@/lib/meeting/avatarColor";
import styles from "@/styles/shared/AgentAvatar.module.css";
import type { AgentAvatarProps } from "@/types/components/AgentAvatarProps";

export function AgentAvatar({ agentId, name, isPicked = false }: AgentAvatarProps) {
  return (
    <span className={styles.avatar} style={{ background: avatarColor(agentId) }} aria-hidden="true">
      {name.charAt(0)}
      {isPicked && (
        <span className={styles.tick}>
          <Icon shape={Check} />
        </span>
      )}
    </span>
  );
}
