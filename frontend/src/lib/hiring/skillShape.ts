import {
  Accessibility, Atom, BadgeCheck, Braces, CalendarCheck, ClipboardList, Cog, Database, FlaskConical, Hexagon, Layers, ListChecks,
  MonitorSmartphone, Palette, Plug, RefreshCw, Smartphone, Sparkles, SquareCode, Tag, Zap, type LucideIcon,
} from "lucide-react";

const shapes: Record<string, LucideIcon> = {
  accessibility: Accessibility,
  animations: Sparkles,
  api: Plug,
  apis: Plug,
  "booking apis": CalendarCheck,
  css: Palette,
  database: Database,
  "design systems": Layers,
  fastapi: Zap,
  "mobile pages": Smartphone,
  nextjs: MonitorSmartphone,
  node: Hexagon,
  planning: ClipboardList,
  postgres: Database,
  python: SquareCode,
  react: Atom,
  requirements: ListChecks,
  rust: Cog,
  scrum: RefreshCw,
  "sign-off": BadgeCheck,
  testing: FlaskConical,
  typescript: Braces,
  vue: Layers,
};

export function skillShape(skill: string): LucideIcon {
  return shapes[skill.toLowerCase()] ?? Tag;
}
