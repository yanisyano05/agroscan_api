"use client";

import { cn } from "@/lib/utils";
import { CSSProperties } from "react";

interface BorderBeamProps {
  className?: string;
  size?: number;
  duration?: number;
  borderWidth?: number;
  anchor?: number;
  colorFrom?: string;
  colorTo?: string;
  delay?: number;
}

export const BorderBeam = ({
  className,
  size = 200,
  duration = 15,
  anchor = 90,
  borderWidth = 1.5,
  colorFrom = "#52B788",
  colorTo = "#C9A227",
  delay = 0,
}: BorderBeamProps) => {
  return (
    <div
      style={
        {
          "--size": size,
          "--duration": duration,
          "--anchor": anchor,
          "--border-width": borderWidth,
          "--color-from": colorFrom,
          "--color-to": colorTo,
          "--delay": `-${delay}s`,
        } as CSSProperties
      }
      className={cn(
        "pointer-events-none absolute inset-0 rounded-[inherit] [border:calc(var(--border-width)*1px)_solid_transparent]",
        "[background:linear-gradient(var(--background),var(--background))_padding-box,conic-gradient(from_calc(360deg*(var(--anchor)/100)),var(--color-from)_0%,var(--color-to)_var(--beam-stop,10%),transparent_var(--beam-stop,50%),transparent_calc(var(--beam-stop,50%)+10%),var(--color-from)_100%)_border-box]",
        "[--beam-stop:10%] [animation:border-beam_calc(var(--duration)*1s)_infinite_linear]",
        "[animation-delay:var(--delay)]",
        className
      )}
    />
  );
};
