"use client";

import { useEffect, useState } from "react";

export function useClockTime() {
  const [now, setNow] = useState<Date | null>(null);

  useEffect(() => {
    const showTime = () => setNow(new Date());
    showTime();
    const timer = setInterval(showTime, 15000);
    return () => clearInterval(timer);
  }, []);

  return now ? now.toLocaleTimeString([], { hour: "numeric", minute: "2-digit" }) : "";
}
