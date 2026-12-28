import { z } from "zod";

export const brandSchema = z.object({
  productName: z.string(),
  tagline: z.string(),
  primaryColor: z.string(),
  accentColor: z.string(),
  backgroundColor: z.string(),
  cardColor: z.string(),
  textColor: z.string(),
  secondaryTextColor: z.string(),
  borderColor: z.string(),
  logoUrl: z.string().optional(),
});

export const musicSchema = z.object({
  file: z.string(),
  volume: z.number(),
  volumeUnderVoiceover: z.number(),
});

export const voiceoverSchema = z.object({
  voice: z.string(),
  language: z.string(),
  folder: z.string(),
});

export const iconNameSchema = z.enum([
  "fingerprint",
  "star",
  "hand",
  "network",
  "monitor",
  "server",
  "workflow",
  "brain",
  "shield",
  "mic",
  "video",
  "key",
  "wrench",
  "layers",
  "users",
  "search",
  "scale",
  "eye",
  "check",
  "alert",
  "file",
  "megaphone",
  "badge",
  "stop",
  "user",
]);

export const problemCardSchema = z.object({
  icon: iconNameSchema,
  illustration: z.enum(["impersonation", "fake-reviews", "bad-work"]),
  question: z.string(),
  metric: z.string(),
  metricCaption: z.string(),
  answer: z.string(),
});

export const problemAskSchema = z.object({
  icon: iconNameSchema,
  text: z.string(),
});

export const problemExplainerDataSchema = z.object({
  label: z.string(),
  title: z.string(),
  cards: z.array(problemCardSchema).min(1),
  asksLabel: z.string(),
  asks: z.array(problemAskSchema).min(1),
  source: z.string(),
});

export const solutionStepSchema = z.object({
  icon: iconNameSchema,
  name: z.string(),
  detail: z.string(),
  layerIndex: z.number().int().nonnegative(),
  componentIndex: z.number().int().nonnegative(),
});

export const architectureComponentSchema = z.object({
  icon: iconNameSchema,
  name: z.string(),
  detail: z.string(),
});

export const architectureLayerSchema = z.object({
  folder: z.string(),
  tech: z.string(),
  components: z.array(architectureComponentSchema).min(1),
});

export const architectureExplainerDataSchema = z.object({
  label: z.string(),
  title: z.string(),
  steps: z.array(solutionStepSchema).min(1),
  layers: z.array(architectureLayerSchema).min(1),
  stopLabel: z.string(),
});

export const diagramPointSchema = z.object({
  x: z.number(),
  y: z.number(),
});

export const diagramGroupSchema = z.object({
  label: z.string(),
  x: z.number(),
  y: z.number(),
  width: z.number(),
  height: z.number(),
  isInner: z.boolean(),
  delayFrames: z.number().int().nonnegative(),
});

export const diagramNodeSchema = z.object({
  kind: z.enum(["icon", "person", "bot"]),
  icon: iconNameSchema,
  label: z.string(),
  x: z.number(),
  y: z.number(),
  delayFrames: z.number().int().nonnegative(),
});

export const diagramEdgeSchema = z.object({
  points: z.array(diagramPointSchema).min(2),
  isDashed: z.boolean(),
  delayFrames: z.number().int().nonnegative(),
  caption: z.string(),
  captionX: z.number(),
  captionY: z.number(),
});

export const architectureDiagramDataSchema = z.object({
  label: z.string(),
  title: z.string(),
  groups: z.array(diagramGroupSchema),
  nodes: z.array(diagramNodeSchema).min(1),
  edges: z.array(diagramEdgeSchema),
  pulsePath: z.array(diagramPointSchema).min(2),
});

export const stackTileSchema = z.object({
  icon: iconNameSchema,
  name: z.string(),
  use: z.string(),
});

export const stackExplainerDataSchema = z.object({
  label: z.string(),
  title: z.string(),
  tiles: z.array(stackTileSchema).min(1),
});

export const requirementRowSchema = z.object({
  icon: iconNameSchema,
  asks: z.string(),
  answer: z.string(),
  status: z.string(),
  isPartial: z.boolean(),
});

export const requirementsExplainerDataSchema = z.object({
  label: z.string(),
  title: z.string(),
  rows: z.array(requirementRowSchema).min(1),
});

export const logoUnfoldDataSchema = z.object({
  wordmark: z.string().optional(),
});

export const heroShowcaseDataSchema = z.object({
  firstHeadline: z.string(),
  secondHeadline: z.string(),
  screenshotUrl: z.string(),
});

export const wordPulseDataSchema = z.object({
  words: z.array(z.string()).min(1),
  wordStartFrames: z.array(z.number()).optional(),
});

export const uiHover3DDataSchema = z.object({
  windowLabel: z.string().optional(),
  screenshotUrl: z.string(),
});

export const agentTerminalDataSchema = z.object({
  windowTitle: z.string(),
  statusLabel: z.string(),
  command: z.string(),
  outputLines: z.array(z.string()).min(1),
});

export const checklistStepSchema = z.object({
  title: z.string(),
  detail: z.string().optional(),
  badge: z.string().optional(),
});

export const aiChecklistDataSchema = z.object({
  headerText: z.string(),
  steps: z.array(checklistStepSchema).min(1),
  summaryText: z.string(),
});

export const statRollDataSchema = z.object({
  prefixText: z.string(),
  targetValue: z.number(),
  suffix: z.string().optional(),
  trailingText: z.string().optional(),
});

export const callToActionDataSchema = z.object({
  buttonLabel: z.string(),
  bottomText: z.string().optional(),
});

export const problemExplainerPropsSchema = problemExplainerDataSchema.extend({
  brand: brandSchema,
});

export const architectureExplainerPropsSchema =
  architectureExplainerDataSchema.extend({
    brand: brandSchema,
  });

export const stackExplainerPropsSchema = stackExplainerDataSchema.extend({
  brand: brandSchema,
});

export const requirementsExplainerPropsSchema =
  requirementsExplainerDataSchema.extend({
    brand: brandSchema,
  });

export const logoUnfoldPropsSchema = logoUnfoldDataSchema.extend({
  brand: brandSchema,
});

export const heroShowcasePropsSchema = heroShowcaseDataSchema.extend({
  brand: brandSchema,
});

export const wordPulsePropsSchema = wordPulseDataSchema.extend({
  brand: brandSchema,
});

export const uiHover3DPropsSchema = uiHover3DDataSchema.extend({
  brand: brandSchema,
});

export const agentTerminalPropsSchema = agentTerminalDataSchema.extend({
  brand: brandSchema,
});

export const aiChecklistPropsSchema = aiChecklistDataSchema.extend({
  brand: brandSchema,
});

export const statRollPropsSchema = statRollDataSchema.extend({
  brand: brandSchema,
});

export const callToActionPropsSchema = callToActionDataSchema.extend({
  brand: brandSchema,
});

const sceneBaseSchema = z.object({
  id: z.string(),
  durationInFrames: z.number().int().positive(),
  narration: z.string(),
  voiceoverFile: z.string().optional(),
  endsOnBar: z.number().int().nonnegative().optional(),
  waitFrames: z.number().int().positive().optional(),
  holdFromFrame: z.number().int().positive().optional(),
});

export const sceneSchema = z.discriminatedUnion("templateName", [
  sceneBaseSchema.extend({
    templateName: z.literal("problem-explainer"),
    data: problemExplainerDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("architecture-diagram"),
    data: architectureDiagramDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("architecture-explainer"),
    data: architectureExplainerDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("stack-explainer"),
    data: stackExplainerDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("requirements-explainer"),
    data: requirementsExplainerDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("logo-unfold"),
    data: logoUnfoldDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("hero-showcase"),
    data: heroShowcaseDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("word-pulse"),
    data: wordPulseDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("3d-ui-hover"),
    data: uiHover3DDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("agent-terminal"),
    data: agentTerminalDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("ai-checklist"),
    data: aiChecklistDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("stat-roll"),
    data: statRollDataSchema,
  }),
  sceneBaseSchema.extend({
    templateName: z.literal("call-to-action"),
    data: callToActionDataSchema,
  }),
]);

export const videoProjectSchema = z.object({
  fps: z.number().int().positive(),
  width: z.number().int().positive(),
  height: z.number().int().positive(),
  brand: brandSchema,
  music: musicSchema,
  voiceover: voiceoverSchema,
  scenes: z.array(sceneSchema).min(1),
});

export type Brand = z.infer<typeof brandSchema>;
export type IconName = z.infer<typeof iconNameSchema>;
export type ProblemCard = z.infer<typeof problemCardSchema>;
export type ProblemAsk = z.infer<typeof problemAskSchema>;
export type SolutionStep = z.infer<typeof solutionStepSchema>;
export type ArchitectureLayer = z.infer<typeof architectureLayerSchema>;
export type ArchitectureComponent = z.infer<typeof architectureComponentSchema>;
export type DiagramPoint = z.infer<typeof diagramPointSchema>;
export type DiagramGroup = z.infer<typeof diagramGroupSchema>;
export type DiagramNode = z.infer<typeof diagramNodeSchema>;
export type DiagramEdge = z.infer<typeof diagramEdgeSchema>;
export type StackTile = z.infer<typeof stackTileSchema>;
export type RequirementRow = z.infer<typeof requirementRowSchema>;
export type Music = z.infer<typeof musicSchema>;
export type Voiceover = z.infer<typeof voiceoverSchema>;
export type VideoScene = z.infer<typeof sceneSchema>;
export type VideoProject = z.infer<typeof videoProjectSchema>;
