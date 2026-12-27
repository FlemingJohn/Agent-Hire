import { JoinScreen } from "@/components/session/JoinScreen";

export default async function JoinPage({ params }: PageProps<"/join/[inviteCode]">) {
  const { inviteCode } = await params;
  return <JoinScreen inviteCode={inviteCode} />;
}
