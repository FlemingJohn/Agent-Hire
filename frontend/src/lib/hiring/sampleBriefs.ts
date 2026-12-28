import { CalendarDays, Stethoscope, Wrench } from "lucide-react";
import type { SampleBrief } from "@/types/hiring/SampleBrief";

export function sampleBriefs(): SampleBrief[] {
  return [
    {
      shape: Stethoscope,
      projectName: "Clinic booking",
      briefText:
        "Maple Clinic wants a small web app where patients book a doctor appointment slot. Each slot takes one patient. Patients see the free slots on a page, book from their phone and get an email. Out of scope: payments.",
    },
    {
      shape: Wrench,
      projectName: "Tool library",
      briefText:
        "Our neighbourhood tool library lends drills, ladders and saws to 300 members. We want a web page where members see which tools are free and reserve one for a weekend. We have two volunteers and lend about 60 tools a month. Out of scope: payments.",
    },
    {
      shape: CalendarDays,
      projectName: "Campus events",
      briefText:
        "Our student council runs about 40 free events a month. We want a small web app where students see upcoming events and how many seats are left, and take a seat with one tap. When an event is full, nobody else can join it. Out of scope: payments.",
    },
  ];
}
