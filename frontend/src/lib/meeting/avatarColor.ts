export function avatarColor(agentId: string): string {
  const colors: Record<string, string> = {
    atlas: "#1a73e8",
    nova: "#e8710a",
    forge: "#188038",
    client: "#a142f4",
  };
  return colors[agentId] ?? "#5f6368";
}
