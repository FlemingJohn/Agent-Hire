import { MatchingScreen } from "@/components/matching/MatchingScreen";

export default async function MatchingPage({ params }: PageProps<"/projects/[projectId]/matching">) {
  const { projectId } = await params;
  return <MatchingScreen projectId={projectId} />;
}
