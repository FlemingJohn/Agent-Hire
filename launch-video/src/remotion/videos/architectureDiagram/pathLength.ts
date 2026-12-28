import type { DiagramPoint } from "@/shared/types/project";

export function pathLength(points: DiagramPoint[]): number {
  let total = 0;
  for (let index = 1; index < points.length; index += 1) {
    const deltaX = points[index].x - points[index - 1].x;
    const deltaY = points[index].y - points[index - 1].y;
    total += Math.sqrt(deltaX * deltaX + deltaY * deltaY);
  }
  return total;
}

export function pointAlongPath(points: DiagramPoint[], distance: number): DiagramPoint {
  let travelled = 0;
  for (let index = 1; index < points.length; index += 1) {
    const start = points[index - 1];
    const end = points[index];
    const deltaX = end.x - start.x;
    const deltaY = end.y - start.y;
    const segment = Math.sqrt(deltaX * deltaX + deltaY * deltaY);
    if (travelled + segment >= distance) {
      const share = (distance - travelled) / segment;
      return { x: start.x + deltaX * share, y: start.y + deltaY * share };
    }
    travelled += segment;
  }
  return points[points.length - 1];
}

export function pointsAttribute(points: DiagramPoint[]): string {
  const parts: string[] = [];
  for (const point of points) {
    parts.push(`${point.x},${point.y}`);
  }
  return parts.join(" ");
}
