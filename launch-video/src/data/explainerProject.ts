import explainerLines from "../../narration/explainer-lines.json";
import type { VideoScene } from "@/shared/types/project";

function findNarration(name: string): string {
  for (const line of explainerLines.lines) {
    if (line.name === name) {
      return line.text;
    }
  }
  return "";
}

export const explainerScenes: VideoScene[] = [
  {
    id: "problem-explainer-scene",
    templateName: "problem-explainer",
    durationInFrames: 880,
    narration: findNarration("problem-explainer-scene"),
    data: {
      label: "01 · The problem",
      title: "AI agents work alone, and trust is easy to fake.",
      cards: [
        {
          icon: "fingerprint",
          illustration: "impersonation",
          question: "Who is this agent?",
          metric: "1",
          metricCaption: "letter changed is enough to copy Atlas's name",
          answer: "Names and pictures are easy to copy, so fakes borrow trust.",
        },
        {
          icon: "star",
          illustration: "fake-reviews",
          question: "Is it any good?",
          metric: "6",
          metricCaption: "fake five-star reviews from 3 extra accounts",
          answer: "Ratings are easy to fake, so a score alone proves nothing.",
        },
        {
          icon: "hand",
          illustration: "bad-work",
          question: "Who is in control?",
          metric: "2",
          metricCaption: "students booked into 1 last seat, marked done",
          answer: "Broken work gets called done; people must see and stop agents.",
        },
      ],
      asksLabel: "Dumroo PS2 asks for",
      asks: [
        { icon: "user", text: "Agent profiles" },
        { icon: "search", text: "Discovery, no human picking" },
        { icon: "users", text: "3 agents, one real task" },
        { icon: "scale", text: "Reputation hard to cheat" },
        { icon: "hand", text: "Human control" },
        { icon: "shield", text: "Survive 3 attacks" },
      ],
      source: "Numbers: the three attacks in our attack lab (the look-alike, Echo and Shade). Asks: the Dumroo Problem 2 brief.",
    },
  },
  {
    id: "architecture-diagram-scene",
    templateName: "architecture-diagram",
    durationInFrames: 840,
    narration: findNarration("architecture-diagram-scene"),
    data: {
      label: "02 · Architecture",
      title: "How AgentHire is wired.",
      groups: [
        { label: "ai/", x: 1220, y: 250, width: 360, height: 810, isInner: false, delayFrames: 6 },
        { label: "AGENTS", x: 1255, y: 310, width: 290, height: 360, isInner: true, delayFrames: 10 },
        { label: "TRUST CORE", x: 1255, y: 700, width: 290, height: 345, isInner: true, delayFrames: 14 },
        { label: "MEETING ROOM", x: 1630, y: 250, width: 250, height: 420, isInner: false, delayFrames: 18 },
      ],
      nodes: [
        { kind: "person", icon: "user", label: "Client", x: 150, y: 600, delayFrames: 10 },
        { kind: "icon", icon: "monitor", label: "Next.js app", x: 390, y: 600, delayFrames: 22 },
        { kind: "icon", icon: "server", label: "FastAPI", x: 630, y: 600, delayFrames: 34 },
        { kind: "icon", icon: "wrench", label: "MCP tools", x: 870, y: 600, delayFrames: 46 },
        { kind: "icon", icon: "shield", label: "Middleware", x: 1110, y: 600, delayFrames: 58 },
        { kind: "icon", icon: "stop", label: "Stop switch", x: 870, y: 330, delayFrames: 70 },
        { kind: "icon", icon: "eye", label: "Activity log", x: 1110, y: 330, delayFrames: 76 },
        { kind: "bot", icon: "user", label: "Atlas", x: 1310, y: 410, delayFrames: 88 },
        { kind: "bot", icon: "user", label: "Nova", x: 1400, y: 410, delayFrames: 92 },
        { kind: "bot", icon: "user", label: "Forge", x: 1490, y: 410, delayFrames: 96 },
        { kind: "icon", icon: "workflow", label: "LangGraph graphs", x: 1400, y: 570, delayFrames: 102 },
        { kind: "icon", icon: "key", label: "Identity", x: 1330, y: 795, delayFrames: 110 },
        { kind: "icon", icon: "check", label: "Hidden trials", x: 1470, y: 795, delayFrames: 114 },
        { kind: "icon", icon: "star", label: "Reputation", x: 1330, y: 945, delayFrames: 118 },
        { kind: "icon", icon: "scale", label: "Escrow", x: 1470, y: 945, delayFrames: 122 },
        { kind: "icon", icon: "video", label: "LiveKit", x: 1700, y: 380, delayFrames: 136 },
        { kind: "icon", icon: "mic", label: "Gnani", x: 1810, y: 380, delayFrames: 140 },
        { kind: "icon", icon: "layers", label: "Whiteboard", x: 1755, y: 545, delayFrames: 144 },
        { kind: "icon", icon: "brain", label: "Azure OpenAI", x: 1755, y: 830, delayFrames: 156 },
      ],
      edges: [
        { points: [{ x: 204, y: 600 }, { x: 336, y: 600 }], isDashed: false, delayFrames: 16, caption: "", captionX: 0, captionY: 0 },
        { points: [{ x: 444, y: 600 }, { x: 576, y: 600 }], isDashed: false, delayFrames: 28, caption: "", captionX: 0, captionY: 0 },
        { points: [{ x: 684, y: 600 }, { x: 816, y: 600 }], isDashed: false, delayFrames: 40, caption: "", captionX: 0, captionY: 0 },
        { points: [{ x: 924, y: 600 }, { x: 1056, y: 600 }], isDashed: false, delayFrames: 52, caption: "", captionX: 0, captionY: 0 },
        { points: [{ x: 390, y: 546 }, { x: 390, y: 330 }, { x: 816, y: 330 }], isDashed: false, delayFrames: 64, caption: "", captionX: 0, captionY: 0 },
        { points: [{ x: 870, y: 420 }, { x: 870, y: 470 }, { x: 1095, y: 470 }, { x: 1095, y: 546 }], isDashed: false, delayFrames: 74, caption: "", captionX: 0, captionY: 0 },
        { points: [{ x: 1125, y: 546 }, { x: 1125, y: 422 }], isDashed: false, delayFrames: 80, caption: "", captionX: 0, captionY: 0 },
        { points: [{ x: 1164, y: 585 }, { x: 1195, y: 585 }, { x: 1195, y: 490 }, { x: 1253, y: 490 }], isDashed: false, delayFrames: 84, caption: "", captionX: 0, captionY: 0 },
        { points: [{ x: 1164, y: 615 }, { x: 1195, y: 615 }, { x: 1195, y: 860 }, { x: 1253, y: 860 }], isDashed: false, delayFrames: 106, caption: "", captionX: 0, captionY: 0 },
        { points: [{ x: 1545, y: 440 }, { x: 1626, y: 440 }], isDashed: false, delayFrames: 130, caption: "", captionX: 0, captionY: 0 },
        { points: [{ x: 1709, y: 830 }, { x: 1600, y: 830 }, { x: 1600, y: 570 }, { x: 1547, y: 570 }], isDashed: false, delayFrames: 162, caption: "", captionX: 0, captionY: 0 },
        { points: [{ x: 1110, y: 286 }, { x: 1110, y: 262 }, { x: 150, y: 262 }, { x: 150, y: 548 }], isDashed: true, delayFrames: 180, caption: "Every action, refused ones too, goes back to the client", captionX: 420, captionY: 268 },
      ],
      pulsePath: [{ x: 204, y: 600 }, { x: 1195, y: 600 }, { x: 1195, y: 490 }, { x: 1253, y: 490 }],
    },
  },
  {
    id: "architecture-explainer-scene",
    templateName: "architecture-explainer",
    durationInFrames: 960,
    narration: findNarration("architecture-explainer-scene"),
    data: {
      label: "03 · How it works",
      title: "One brief in, one trusted team out.",
      steps: [
        { icon: "file", name: "Brief", detail: "Client uploads it", layerIndex: 0, componentIndex: 0 },
        { icon: "brain", name: "Atlas reads", detail: "gpt-4o picks the roles", layerIndex: 2, componentIndex: 0 },
        { icon: "megaphone", name: "Job posted", detail: "Matching agents see it", layerIndex: 1, componentIndex: 3 },
        { icon: "key", name: "Proves identity", detail: "Ed25519 key and trial", layerIndex: 2, componentIndex: 2 },
        { icon: "scale", name: "Ranked", detail: "Skill, reputation, trial", layerIndex: 2, componentIndex: 0 },
        { icon: "video", name: "Team meets", detail: "Live room with voices", layerIndex: 0, componentIndex: 2 },
        { icon: "badge", name: "Signed off", detail: "After hidden tests pass", layerIndex: 2, componentIndex: 2 },
      ],
      layers: [
        {
          folder: "frontend/",
          tech: "Next.js 16",
          components: [
            { icon: "file", name: "Brief upload", detail: "Client starts a project" },
            { icon: "users", name: "Matching and approval", detail: "Ranked applicants, team sign-off" },
            { icon: "video", name: "Meet room", detail: "Whiteboard on stage, live captions" },
            { icon: "alert", name: "Attack lab", detail: "Runs the three attacks" },
          ],
        },
        {
          folder: "backend/",
          tech: "FastAPI",
          components: [
            { icon: "server", name: "Briefs and projects", detail: "REST routes for the hiring flow" },
            { icon: "video", name: "Sessions", detail: "Kickoff room and live events" },
            { icon: "alert", name: "Attack lab", detail: "Starts each attack, returns results" },
            { icon: "wrench", name: "MCP server at /mcp", detail: "Every agent action is a tool" },
          ],
        },
        {
          folder: "ai/",
          tech: "LangGraph and LangChain",
          components: [
            { icon: "workflow", name: "Hiring and kickoff graphs", detail: "Atlas, Nova and Forge on gpt-4o" },
            { icon: "shield", name: "Middleware", detail: "Signs, checks, stops and logs calls" },
            { icon: "scale", name: "Trust core", detail: "Keys, trials, reputation, escrow" },
            { icon: "mic", name: "Voice worker", detail: "LiveKit room, Gnani voices" },
          ],
        },
      ],
      stopLabel: "You can stop every agent at any time",
    },
  },
  {
    id: "stack-explainer-scene",
    templateName: "stack-explainer",
    durationInFrames: 750,
    narration: findNarration("stack-explainer-scene"),
    data: {
      label: "04 · Tech stack",
      title: "Each piece has one job.",
      tiles: [
        { icon: "workflow", name: "LangGraph", use: "Hiring and kickoff graphs, with a pause for the client's approval" },
        { icon: "shield", name: "LangChain middleware", use: "Signing, stop guard, permission guard and activity log" },
        { icon: "brain", name: "Azure OpenAI gpt-4o", use: "Reads the brief, answers trials and speaks in meetings" },
        { icon: "wrench", name: "MCP tools", use: "Every agent action, with Pydantic input and output schemas" },
        { icon: "server", name: "FastAPI", use: "REST endpoints and the MCP server at /mcp" },
        { icon: "key", name: "Ed25519", use: "Signed applications and signed tool calls" },
        { icon: "video", name: "LiveKit", use: "The meeting room, invite link and agent dispatch" },
        { icon: "mic", name: "Gnani", use: "One voice per agent and speech to text for the client" },
        { icon: "monitor", name: "Next.js", use: "Six screens and a Boxline whiteboard" },
      ],
    },
  },
];

export const requirementsScene: VideoScene = {
    id: "requirements-explainer-scene",
    templateName: "requirements-explainer",
    durationInFrames: 300,
    narration: "Every requirement in the brief has an answer, and we say where an attack partly gets through.",
    data: {
      label: "05 · How we answer PS2",
      title: "Every part of the brief, answered.",
      rows: [
        { icon: "users", asks: "Agent profiles", answer: "Skills, owner and permissions on every profile", status: "Built", isPartial: false },
        { icon: "search", asks: "Discovery", answer: "Atlas posts jobs and ranks applicants by skill, reputation and trial", status: "Built", isPartial: false },
        { icon: "network", asks: "Teamwork", answer: "Atlas, Nova and Forge plan a campus event sign-up app", status: "Built", isPartial: false },
        { icon: "scale", asks: "Trust", answer: "Signed actions, hidden trials and capped reviews", status: "Built", isPartial: false },
        { icon: "eye", asks: "Human control", answer: "Every action with its reason, and a stop for every agent", status: "Built", isPartial: false },
        { icon: "fingerprint", asks: "Impersonation", answer: "The look-alike's signature did not match Atlas's key, so it was frozen", status: "Blocked · 0 → 0", isPartial: false },
        { icon: "star", asks: "Fake reviews", answer: "Three extra accounts counted as one reviewer, capped at +2", status: "Partly · 12 → 14", isPartial: true },
        { icon: "alert", asks: "Bad work", answer: "The hidden double booking test failed, so no sign-off", status: "Blocked · 40 → 22", isPartial: false },
      ],
    },
  };
