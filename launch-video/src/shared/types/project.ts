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

export const voiceoverSchema = z.object({
  voice: z.string(),
  language: z.string(),
  folder: z.string(),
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
});

export const sceneSchema = z.discriminatedUnion("templateName", [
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
  voiceover: voiceoverSchema,
  scenes: z.array(sceneSchema).min(1),
});

export type Brand = z.infer<typeof brandSchema>;
export type Voiceover = z.infer<typeof voiceoverSchema>;
export type VideoScene = z.infer<typeof sceneSchema>;
export type VideoProject = z.infer<typeof videoProjectSchema>;
