"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import styles from "@/styles/shared/AppHeader.module.css";
import type { NavLinkProps } from "@/types/components/NavLinkProps";

export function NavLink({ href, children }: NavLinkProps) {
  const isHere = usePathname() === href;

  return (
    <Link className={`${styles.link} ${isHere ? styles.here : ""}`} href={href} aria-current={isHere ? "page" : undefined}>
      {children}
    </Link>
  );
}
