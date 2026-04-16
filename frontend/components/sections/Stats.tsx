"use client";

import { BlurFade } from "@/components/magicui/blur-fade";
import { NumberTicker } from "@/components/magicui/number-ticker";
import { Leaf, Server, Zap, Shield } from "lucide-react";

const stats = [
  {
    icon: Leaf,
    value: 38,
    suffix: "+",
    label: "Plant Conditions",
    description: "Apples, tomatoes, corn, grapes, peppers, potatoes & more",
    accent: "#52B788",
    delay: 0.1,
  },
  {
    icon: Server,
    value: 40,
    suffix: "+",
    label: "API Endpoints",
    description: "Auth, plants, gardens, diseases, diagnostics, treatments",
    accent: "#C9A227",
    delay: 0.2,
  },
  {
    icon: Zap,
    value: 99,
    suffix: "%",
    label: "Detection Accuracy",
    description: "Validated on multi-crop benchmark datasets",
    accent: "#8FD5A6",
    delay: 0.3,
  },
  {
    icon: Shield,
    value: 100,
    suffix: "%",
    label: "Secure",
    description: "JWT dual-token auth, OTP recovery, rate limiting",
    accent: "#60A5FA",
    delay: 0.4,
  },
];

export function Stats() {
  return (
    <section id="stats" className="relative py-32">
      {/* Divider gradient */}
      <div className="absolute top-0 left-0 right-0 h-px bg-gradient-to-r from-transparent via-[#2A4D30] to-transparent" />
      <div className="absolute bottom-0 left-0 right-0 h-px bg-gradient-to-r from-transparent via-[#2A4D30] to-transparent" />

      {/* Deep bg */}
      <div className="absolute inset-0 bg-[#07130A]" />

      <div className="relative z-10 max-w-7xl mx-auto px-6">
        <BlurFade delay={0.05} inView>
          <div className="text-center mb-20">
            <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full border border-[#52B788]/20 bg-[#52B788]/5 text-xs text-[#52B788] mb-6">
              By the numbers
            </div>
            <h2 className="font-display text-5xl lg:text-6xl font-semibold text-[#C8DCC6] mb-4">
              Built for scale.
              <br />
              <span className="text-gradient-green">Proven in fields.</span>
            </h2>
          </div>
        </BlurFade>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {stats.map((stat) => (
            <BlurFade key={stat.label} delay={stat.delay} inView>
              <div className="relative rounded-2xl border border-[#1C3A22] bg-[#0C1C0E] p-6 group hover:border-[#2A4D30] transition-colors duration-300 overflow-hidden">
                {/* Icon */}
                <div
                  className="w-10 h-10 rounded-xl flex items-center justify-center mb-6 border transition-colors duration-300"
                  style={{ borderColor: `${stat.accent}30`, background: `${stat.accent}10` }}
                >
                  <stat.icon className="w-5 h-5" style={{ color: stat.accent }} strokeWidth={1.5} />
                </div>

                {/* Number */}
                <div
                  className="font-display text-5xl font-semibold mb-1 leading-none tabular-nums"
                  style={{ color: stat.accent }}
                >
                  <NumberTicker
                    value={stat.value}
                    suffix={stat.suffix}
                    delay={stat.delay}
                    className="text-5xl font-semibold leading-none"
                  />
                </div>

                {/* Label */}
                <div className="text-sm font-medium text-[#C8DCC6] mt-2 mb-1">{stat.label}</div>
                <div className="text-xs text-[#4A6B52] leading-relaxed">{stat.description}</div>

                {/* Hover glow */}
                <div
                  className="absolute inset-0 opacity-0 group-hover:opacity-[0.04] transition-opacity duration-500 rounded-2xl"
                  style={{ background: stat.accent }}
                />
              </div>
            </BlurFade>
          ))}
        </div>
      </div>
    </section>
  );
}
