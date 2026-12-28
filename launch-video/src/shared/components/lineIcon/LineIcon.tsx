import React from "react";
import {
  AlertTriangle,
  BadgeCheck,
  Brain,
  Check,
  Eye,
  FileText,
  Fingerprint,
  Hand,
  KeyRound,
  Layers,
  Megaphone,
  Mic,
  Monitor,
  Network,
  OctagonX,
  Scale,
  Search,
  Server,
  ShieldCheck,
  Star,
  UserRound,
  Users,
  Video,
  Workflow,
  Wrench,
} from "lucide-react";
import type { LineIconProps } from "./LineIcon.interface";
import styles from "./LineIcon.module.css";

const ICONS = {
  fingerprint: Fingerprint,
  star: Star,
  hand: Hand,
  network: Network,
  monitor: Monitor,
  server: Server,
  workflow: Workflow,
  brain: Brain,
  shield: ShieldCheck,
  mic: Mic,
  video: Video,
  key: KeyRound,
  wrench: Wrench,
  layers: Layers,
  users: Users,
  search: Search,
  scale: Scale,
  eye: Eye,
  check: Check,
  alert: AlertTriangle,
  file: FileText,
  megaphone: Megaphone,
  badge: BadgeCheck,
  stop: OctagonX,
  user: UserRound,
};

export const LineIcon: React.FC<LineIconProps> = ({ name, size }) => {
  const Icon = ICONS[name];
  return <Icon className={styles.icon} size={size} strokeWidth={1.6} />;
};
