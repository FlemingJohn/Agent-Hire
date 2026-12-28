"use client";

import { useEffect, useRef } from "react";

export function useScrollToEnd<Element extends HTMLElement>(itemCount: number) {
  const list = useRef<Element>(null);

  useEffect(() => {
    list.current?.scrollTo({ top: list.current.scrollHeight });
  }, [itemCount]);

  return list;
}
