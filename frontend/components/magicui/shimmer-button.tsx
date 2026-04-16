"use client";

import React, { CSSProperties } from "react";
import { cn } from "@/lib/utils";

interface ShimmerButtonProps extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  shimmerColor?: string;
  shimmerSize?: string;
  borderRadius?: string;
  shimmerDuration?: string;
  background?: string;
  className?: string;
  children?: React.ReactNode;
}

export const ShimmerButton = React.forwardRef<HTMLButtonElement, ShimmerButtonProps>(
  (
    {
      shimmerColor = "#52B788",
      shimmerSize = "0.1em",
      shimmerDuration = "2s",
      borderRadius = "12px",
      background = "rgba(12, 28, 14, 0.9)",
      className,
      children,
      ...props
    },
    ref
  ) => {
    return (
      <button
        style={
          {
            "--shimmer-color": shimmerColor,
            "--shimmer-size": shimmerSize,
            "--shimmer-duration": shimmerDuration,
            "--border-radius": borderRadius,
            "--background": background,
          } as CSSProperties
        }
        className={cn(
          "group relative z-0 flex cursor-pointer items-center justify-center gap-2 overflow-hidden whitespace-nowrap px-6 py-3 text-white",
          "transform-gpu transition-transform duration-300 ease-in-out active:translate-y-[1px]",
          "[background:var(--background)]",
          "[border-radius:var(--border-radius)]",
          "border border-[#2A4D30]",
          className
        )}
        ref={ref}
        {...props}
      >
        {/* shimmer */}
        <div
          className={cn(
            "absolute inset-0 -z-30 overflow-visible [container-type:size]",
          )}
        >
          <div
            className="absolute inset-0 h-full animate-shimmer w-[200%] -translate-x-full"
            style={{
              background: `linear-gradient(90deg, transparent 0%, ${shimmerColor}25 50%, transparent 100%)`,
            }}
          />
        </div>

        {/* content */}
        <div className="relative z-10 flex items-center gap-2">{children}</div>

        {/* background gradient */}
        <div
          className={cn(
            "absolute -z-20 [background:radial-gradient(ellipse_at_top,var(--shimmer-color)_20%,transparent_60%)]",
            "inset-0 opacity-0 transition-opacity duration-500 group-hover:opacity-20",
          )}
        />
      </button>
    );
  }
);

ShimmerButton.displayName = "ShimmerButton";
