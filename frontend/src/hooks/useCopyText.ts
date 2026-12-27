"use client";

import { useState } from "react";

export function useCopyText(text: string) {
  const [isCopied, setIsCopied] = useState(false);

  const copy = async () => {
    await navigator.clipboard?.writeText(text).catch(() => null);
    setIsCopied(true);
  };

  return { isCopied, copy };
}
