import type { Metadata } from "next";
import type { ReactNode } from "react";
import "@/styles/theme.css";
import "@/styles/global.css";

export const metadata: Metadata = {
  title: "AgentHire",
  description: "Upload a brief and get a team of AI agents that find each other, prove who they are and earn trust by working together.",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
