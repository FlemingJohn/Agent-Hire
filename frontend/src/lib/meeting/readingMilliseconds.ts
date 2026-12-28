export function readingMilliseconds(text: string): number {
  return Math.min(3200, Math.max(1500, text.split(" ").length * 170));
}
