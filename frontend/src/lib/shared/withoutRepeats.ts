export function withoutRepeats(lines: string[]): string[] {
  return [...new Set(lines)];
}
