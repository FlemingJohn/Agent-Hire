const CONTENT_LEFT = 120;
const CONTENT_WIDTH = 1680;
const FIRST_STEP_FRAME = 40;
const STEP_GAP_FRAMES = 34;

export const STATION_TOP = 266;
export const CIRCLE_SIZE = 88;
export const STATION_WIDTH = 230;
export const PANEL_TOP = 486;
export const PANEL_GAP = 48;
export const PANEL_HEIGHT = 486;

export function stationCenterX(index: number, count: number): number {
  return CONTENT_LEFT + (index + 0.5) * (CONTENT_WIDTH / count);
}

export function stepReachedFrame(index: number): number {
  return FIRST_STEP_FRAME + index * STEP_GAP_FRAMES;
}

export function panelWidth(count: number): number {
  return (CONTENT_WIDTH - (count - 1) * PANEL_GAP) / count;
}

export function panelLeft(index: number, count: number): number {
  return CONTENT_LEFT + index * (panelWidth(count) + PANEL_GAP);
}

export function findCurrentStep(frame: number, count: number): number {
  let current = -1;
  for (let index = 0; index < count; index += 1) {
    if (frame >= stepReachedFrame(index)) {
      current = index;
    }
  }
  return current;
}
