"use client";

import { motion } from "framer-motion";
import { BlurFade } from "@/components/magicui/blur-fade";
import { ShimmerButton } from "@/components/magicui/shimmer-button";
import { Particles } from "@/components/magicui/particles";
import { ArrowRight, GitBranch } from "lucide-react";

export function CTA() {
  return (
    <section id="get-started" className="relative py-40 overflow-hidden">
      {/* Deep dark background */}
      <div className="absolute inset-0 bg-[#020904]" />

      {/* Particles */}
      <Particles quantity={50} color="#C9A227" className="opacity-30" />

      {/* Center glow */}
      <div
        className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[700px] h-[400px] rounded-full opacity-10 blur-3xl"
        style={{ background: "radial-gradient(ellipse, #C9A227 0%, transparent 70%)" }}
      />

      {/* Decorative grid */}
      <div
        className="absolute inset-0 opacity-[0.03]"
        style={{
          backgroundImage: "linear-gradient(#52B788 1px, transparent 1px), linear-gradient(90deg, #52B788 1px, transparent 1px)",
          backgroundSize: "60px 60px",
        }}
      />

      {/* Top divider */}
      <div className="absolute top-0 left-0 right-0 h-px bg-gradient-to-r from-transparent via-[#C9A227]/40 to-transparent" />

      <div className="relative z-10 max-w-4xl mx-auto px-6 text-center">
        <BlurFade delay={0.05} inView>
          <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full border border-[#C9A227]/30 bg-[#C9A227]/5 text-xs text-[#C9A227] mb-8">
            Ready to integrate?
          </div>
        </BlurFade>

        <BlurFade delay={0.15} inView>
          <h2 className="font-display text-6xl lg:text-8xl font-semibold text-[#C8DCC6] leading-[1.0] mb-8">
            Your plants
            <br />
            <span className="text-gradient-gold">deserve better.</span>
          </h2>
        </BlurFade>

        <BlurFade delay={0.25} inView>
          <p className="text-[#7A9B7E] text-xl leading-relaxed mb-12 max-w-2xl mx-auto">
            Start detecting plant diseases in minutes. AgroScan's REST API integrates
            with your existing app — web, mobile, or IoT device.
          </p>
        </BlurFade>

        <BlurFade delay={0.35} inView>
          <div className="flex flex-col sm:flex-row gap-4 justify-center mb-16">
            <ShimmerButton
              className="text-base font-medium px-8 py-4 rounded-xl"
              shimmerColor="#C9A227"
              background="rgba(201, 162, 39, 0.12)"
              borderRadius="12px"
            >
              <span className="text-[#C8DCC6]">Get API Access</span>
              <ArrowRight className="w-4 h-4 text-[#C9A227]" />
            </ShimmerButton>

            <a
              href="https://github.com/yanisyano05/agroscan_api"
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 px-8 py-4 rounded-xl border border-[#2A4D30] bg-transparent text-base text-[#7A9B7E] hover:border-[#52B788]/40 hover:text-[#C8DCC6] transition-all duration-300"
            >
              <GitBranch className="w-4 h-4" />
              View on GitHub
            </a>
          </div>
        </BlurFade>

        {/* Feature list */}
        <BlurFade delay={0.45} inView>
          <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
            {[
              "Free to explore",
              "JWT Auth included",
              "Full REST API",
              "Open Source",
            ].map((item) => (
              <div key={item} className="flex items-center justify-center gap-2 text-sm text-[#4A6B52]">
                <div className="w-1 h-1 rounded-full bg-[#52B788]" />
                {item}
              </div>
            ))}
          </div>
        </BlurFade>
      </div>
    </section>
  );
}
