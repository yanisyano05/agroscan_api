"use client";

import { motion } from "framer-motion";
import { BlurFade } from "@/components/magicui/blur-fade";
import { BorderBeam } from "@/components/magicui/border-beam";
import {
  Brain,
  ScanLine,
  TreePine,
  BookOpen,
  ActivitySquare,
  FlaskConical,
  ShieldCheck,
  CloudSun,
} from "lucide-react";

interface FeatureCardProps {
  icon: React.ElementType;
  title: string;
  description: string;
  tag?: string;
  large?: boolean;
  accent?: string;
  delay?: number;
}

function FeatureCard({ icon: Icon, title, description, tag, large, accent = "#52B788", delay = 0 }: FeatureCardProps) {
  return (
    <BlurFade delay={delay} inView>
      <motion.div
        whileHover={{ y: -4 }}
        transition={{ duration: 0.3 }}
        className={`relative rounded-2xl border border-[#1C3A22] bg-[#0C1C0E] p-6 h-full overflow-hidden group cursor-default ${large ? "flex flex-col justify-between" : ""}`}
      >
        <BorderBeam
          className="opacity-0 group-hover:opacity-100 transition-opacity duration-500"
          size={120}
          duration={8}
          colorFrom={accent}
          colorTo="#C9A227"
        />

        {/* Glow background */}
        <div
          className="absolute -top-10 -right-10 w-40 h-40 rounded-full opacity-0 group-hover:opacity-10 transition-opacity duration-500 blur-3xl"
          style={{ background: accent }}
        />

        <div>
          {tag && (
            <span
              className="inline-block text-[10px] tracking-widest uppercase px-2.5 py-1 rounded-full border mb-4"
              style={{ color: accent, borderColor: `${accent}40`, background: `${accent}10` }}
            >
              {tag}
            </span>
          )}

          <div
            className="w-10 h-10 rounded-xl flex items-center justify-center mb-4 border"
            style={{ borderColor: `${accent}30`, background: `${accent}10` }}
          >
            <Icon className="w-5 h-5" style={{ color: accent }} strokeWidth={1.5} />
          </div>

          <h3 className="font-display text-xl text-[#C8DCC6] font-semibold mb-2">{title}</h3>
          <p className="text-sm text-[#7A9B7E] leading-relaxed">{description}</p>
        </div>

        {large && (
          <div className="mt-6 pt-4 border-t border-[#1C3A22] flex items-center gap-2 text-xs text-[#4A6B52]">
            <div className="w-1.5 h-1.5 rounded-full bg-[#52B788] animate-pulse" />
            Available via REST API
          </div>
        )}
      </motion.div>
    </BlurFade>
  );
}

const features: FeatureCardProps[] = [
  {
    icon: Brain,
    title: "AI Disease Detection",
    description:
      "Upload a leaf image and receive instant disease identification powered by ML models trained on 38+ plant conditions with confidence scoring.",
    tag: "Core Feature",
    large: true,
    accent: "#52B788",
    delay: 0.1,
  },
  {
    icon: ScanLine,
    title: "Real-time Diagnostics",
    description:
      "Track every scan, store diagnostic records with severity levels — mild, moderate, or severe — and monitor plant health over time.",
    accent: "#52B788",
    delay: 0.15,
  },
  {
    icon: TreePine,
    title: "Garden Management",
    description:
      "Create multiple gardens, organize plants per location, mark favorites, and track health status for every plant in your portfolio.",
    accent: "#8FD5A6",
    delay: 0.2,
  },
  {
    icon: BookOpen,
    title: "Disease Encyclopedia",
    description:
      "Access a comprehensive database of plant diseases with symptoms, treatment protocols, reference images, and associated species.",
    tag: "40+ Diseases",
    large: true,
    accent: "#C9A227",
    delay: 0.25,
  },
  {
    icon: FlaskConical,
    title: "Treatment Protocols",
    description:
      "Receive targeted treatment recommendations for each disease: product names, application instructions, and step-by-step guides.",
    accent: "#C9A227",
    delay: 0.3,
  },
  {
    icon: ActivitySquare,
    title: "Health Monitoring",
    description:
      "Longitudinal plant health tracking with historical diagnostic records, confidence trends, and source attribution (AI vs. manual).",
    accent: "#52B788",
    delay: 0.35,
  },
  {
    icon: ShieldCheck,
    title: "Secure JWT Auth",
    description:
      "Dual-token authentication with 24h access tokens, 7-day refresh tokens, OTP password recovery and token rotation built in.",
    accent: "#60A5FA",
    delay: 0.4,
  },
  {
    icon: CloudSun,
    title: "Weather Integration",
    description:
      "Contextual weather data to correlate environmental conditions with plant health — temperature, humidity, and wind speed.",
    accent: "#8FD5A6",
    delay: 0.45,
  },
];

export function Features() {
  return (
    <section id="features" className="relative py-32">
      {/* Section divider */}
      <div className="max-w-7xl mx-auto px-6">
        <BlurFade delay={0.05} inView>
          <div className="text-center mb-20">
            <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full border border-[#52B788]/20 bg-[#52B788]/5 text-xs text-[#52B788] mb-6">
              Capabilities
            </div>
            <h2 className="font-display text-5xl lg:text-6xl font-semibold text-[#C8DCC6] mb-4">
              Everything your plants
              <br />
              <span className="text-gradient-green">deserve to know</span>
            </h2>
            <p className="text-[#7A9B7E] text-lg max-w-xl mx-auto">
              A complete platform for plant intelligence — from image capture to treatment,
              all through a single unified API.
            </p>
          </div>
        </BlurFade>

        {/* Bento Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
          {/* Row 1: large + small + small */}
          <div className="lg:col-span-1 md:row-span-2">
            <FeatureCard {...features[0]} />
          </div>
          <FeatureCard {...features[1]} />
          <FeatureCard {...features[2]} />

          {/* Row 2 */}
          <FeatureCard {...features[5]} />
          <FeatureCard {...features[6]} />

          {/* Row 3 */}
          <div className="lg:col-span-1 md:row-span-2">
            <FeatureCard {...features[3]} />
          </div>
          <FeatureCard {...features[4]} />
          <FeatureCard {...features[7]} />
        </div>
      </div>
    </section>
  );
}
