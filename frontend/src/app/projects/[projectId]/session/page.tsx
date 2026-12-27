import { SessionScreen } from "@/components/session/SessionScreen";

export default async function SessionPage({ params }: PageProps<"/projects/[projectId]/session">) {
  const { projectId } = await params;
  return <SessionScreen projectId={projectId} inviteCode="" />;
}
