# AgentHire launch video

A 40 second launch video for AgentHire, made with [Remotion](https://www.remotion.dev) on scenes taken from [velo-motions](https://github.com/FlemingJohn/velo-motions), restyled in the AgentHire look: white, black and gray, a plain system font and thin borders.

## Scenes

| Order | Scene | What it shows |
| --- | --- | --- |
| 1 | Logo Unfold | The AgentHire mark and wordmark |
| 2 | Word Pulse | Find, Verify, Hire, Trust, Build |
| 3 | Hero Showcase | The landing page rising into view |
| 4 | Agent Terminal | Atlas hiring a team and rejecting a look-alike |
| 5 | AI Checklist | How AgentHire decides who to trust |
| 6 | 3D UI Hover | The Meet style kickoff room with the whiteboard |
| 7 | Stat Roll | Bad work drops reputation from 40 to 22 |
| 8 | Call to Action | Dumroo Hackathon 2026 and the repository |

Every scene, its text and its narration live in `src/data/defaultProject.ts`.

## Voiceover

The narration is spoken by Gnani text to speech, one file per scene. Without the files the video renders silent. When a scene's voiceover is longer than the scene, the scene grows to fit it.

```bash
export GNANI_API_KEY=your-gnani-key
npm run voiceover
```

This saves one `.wav` per scene in `public/voiceover`.

## Local setup

```bash
cd launch-video
npm install
npm run studio
```

## Render

```bash
npm run voiceover
npm run render
npm run stills
```

The video is saved as `out/agenthire-launch.mp4` and the stills in `out/stills`. To render with a Chrome you already have, add `--browser-executable=/path/to/chrome` to the render command, or set `REMOTION_BROWSER_EXECUTABLE` for the stills.
