import { TeamScreen } from "@/components/team/TeamScreen";

export default async function TeamPage({ params }: PageProps<"/projects/[projectId]/team">) {
  const { projectId } = await params;
  return <TeamScreen projectId={projectId} />;
}
