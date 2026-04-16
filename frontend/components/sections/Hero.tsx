"use client";

import { motion } from "framer-motion";
import { ArrowRight, Scan, Leaf, FlaskConical } from "lucide-react";
import { Particles } from "@/components/magicui/particles";
import { ShimmerButton } from "@/components/magicui/shimmer-button";
import { BlurFade } from "@/components/magicui/blur-fade";

const scanLabels = [
  { label: "Tomato Blight", confidence: 94, color: "#F97316" },
  { label: "Apple Scab", confidence: 87, color: "#60A5FA" },
  { label: "Healthy Leaf", confidence: 99, color: "#52B788" },
];

function ScanVisualization() {
  return (
    <div className="relative w-full max-w-md mx-auto">
      {/* Main scan frame */}
      <div className="relative aspect-square rounded-3xl border border-[#2A4D30] bg-[#0C1C0E] overflow-hidden glow-green">
        {/* Background pattern */}
        <div className="absolute inset-0 opacity-20">
          <div
            className="w-full h-full"
            style={{
              backgroundImage:
                "radial-gradient(circle at 50% 50%, #52B78820 0%, transparent 60%), linear-gradient(90deg, #1C3A2220 1px, transparent 1px), linear-gradient(180deg, #1C3A2220 1px, transparent 1px)",
              backgroundSize: "100% 100%, 32px 32px, 32px 32px",
            }}
          />
        </div>

        {/* Leaf illustration (SVG) */}
        <div className="absolute inset-0 flex items-center justify-center">
          <motion.div
            animate={{ scale: [1, 1.03, 1], rotate: [0, 1, -1, 0] }}
            transition={{ duration: 8, repeat: Infinity, ease: "easeInOut" }}
            className="relative w-52 h-52"
          >
            <svg viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg" className="w-full h-full">
              <defs>
                <linearGradient id="leafGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stopColor="#1B5E20" />
                  <stop offset="50%" stopColor="#2E7D32" />
                  <stop offset="100%" stopColor="#388E3C" />
                </linearGradient>
                <linearGradient id="veinGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                  <stop offset="0%" stopColor="#52B78860" />
                  <stop offset="100%" stopColor="#8FD5A640" />
                </linearGradient>
              </defs>
              {/* Leaf body */}
              <path
                d="M100 20 C60 20, 20 60, 20 110 C20 155, 55 180, 100 175 C145 180, 180 155, 180 110 C180 60, 140 20, 100 20 Z"
                fill="url(#leafGrad)"
                stroke="#52B78840"
                strokeWidth="1"
              />
              {/* Main vein */}
              <path d="M100 170 L100 30" stroke="url(#veinGrad)" strokeWidth="2" strokeLinecap="round" />
              {/* Side veins */}
              <path d="M100 80 L70 60" stroke="url(#veinGrad)" strokeWidth="1" strokeLinecap="round" />
              <path d="M100 80 L130 60" stroke="url(#veinGrad)" strokeWidth="1" strokeLinecap="round" />
              <path d="M100 110 L65 85" stroke="url(#veinGrad)" strokeWidth="1" strokeLinecap="round" />
              <path d="M100 110 L135 85" stroke="url(#veinGrad)" strokeWidth="1" strokeLinecap="round" />
              <path d="M100 140 L68 120" stroke="url(#veinGrad)" strokeWidth="1" strokeLinecap="round" />
              <path d="M100 140 L132 120" stroke="url(#veinGrad)" strokeWidth="1" strokeLinecap="round" />
              {/* Disease spots */}
              <circle cx="75" cy="95" r="8" fill="#C9A22740" stroke="#C9A22760" strokeWidth="1" />
              <circle cx="130" cy="120" r="6" fill="#F9731640" stroke="#F9731660" strokeWidth="1" />
              <circle cx="90" cy="135" r="5" fill="#C9A22730" stroke="#C9A22750" strokeWidth="1" />
            </svg>

            {/* Disease spot markers */}
            <motion.div
              animate={{ scale: [1, 1.2, 1], opacity: [0.7, 1, 0.7] }}
              transition={{ duration: 2, repeat: Infinity }}
              className="absolute top-[44%] left-[30%] w-4 h-4 rounded-full border border-[#C9A227] bg-[#C9A22720]"
            />
            <motion.div
              animate={{ scale: [1, 1.2, 1], opacity: [0.7, 1, 0.7] }}
              transition={{ duration: 2.5, repeat: Infinity, delay: 0.5 }}
              className="absolute top-[58%] right-[25%] w-3 h-3 rounded-full border border-[#F97316] bg-[#F9731620]"
            />
          </motion.div>
        </div>

        {/* Scan line */}
        <motion.div
          animate={{ y: ["0%", "100%"] }}
          transition={{ duration: 2.5, repeat: Infinity, ease: "linear", repeatDelay: 1 }}
          className="absolute left-0 right-0 h-[2px] bg-gradient-to-r from-transparent via-[#52B788] to-transparent"
          style={{ top: "5%" }}
        />

        {/* Corner brackets */}
        {[
          "top-4 left-4 border-t border-l",
          "top-4 right-4 border-t border-r",
          "bottom-4 left-4 border-b border-l",
          "bottom-4 right-4 border-b border-r",
        ].map((cls, i) => (
          <div
            key={i}
            className={`absolute w-6 h-6 ${cls} border-[#52B788] rounded-sm opacity-80`}
          />
        ))}

        {/* Status badge */}
        <div className="absolute bottom-4 left-1/2 -translate-x-1/2">
          <motion.div
            animate={{ opacity: [0.8, 1, 0.8] }}
            transition={{ duration: 1.5, repeat: Infinity }}
            className="flex items-center gap-2 px-3 py-1.5 rounded-full bg-[#0B1A0B]/80 border border-[#1C3A22] text-xs text-[#52B788]"
          >
            <div className="w-1.5 h-1.5 rounded-full bg-[#52B788] animate-pulse" />
            Scanning...
          </motion.div>
        </div>
      </div>

      {/* Floating result cards */}
      <motion.div
        initial={{ opacity: 0, x: 40 }}
        animate={{ opacity: 1, x: 0 }}
        transition={{ delay: 1.2, duration: 0.8 }}
        className="absolute -right-4 top-8 w-52"
      >
        <div className="glass rounded-2xl p-4 border border-[#1C3A22]">
          <div className="text-xs text-[#7A9B7E] mb-2 font-mono">AI Diagnosis</div>
          {scanLabels.map((item, i) => (
            <motion.div
              key={item.label}
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 1.4 + i * 0.2 }}
              className="flex items-center justify-between mb-2"
            >
              <span className="text-xs text-[#C8DCC6]">{item.label}</span>
              <span className="text-xs font-mono font-medium" style={{ color: item.color }}>
                {item.confidence}%
              </span>
            </motion.div>
          ))}
        </div>
      </motion.div>

      {/* Treatment card */}
      <motion.div
        initial={{ opacity: 0, x: -40 }}
        animate={{ opacity: 1, x: 0 }}
        transition={{ delay: 1.6, duration: 0.8 }}
        className="absolute -left-4 bottom-12 w-44"
      >
        <div className="glass rounded-2xl p-3 border border-[#1C3A22]">
          <div className="flex items-center gap-2 mb-1.5">
            <FlaskConical className="w-3.5 h-3.5 text-[#C9A227]" />
            <span className="text-xs text-[#C9A227]">Treatment</span>
          </div>
          <p className="text-[11px] text-[#7A9B7E]">Copper fungicide, 7-day interval</p>
        </div>
      </motion.div>
    </div>
  );
}

export function Hero() {
  return (
    <section className="relative min-h-screen flex items-center overflow-hidden pt-24">
      {/* Background */}
      <div className="absolute inset-0">
        <Particles quantity={60} color="#52B788" className="opacity-40" />
        <div className="absolute inset-0 bg-gradient-to-b from-[#040C06] via-[#040C06] to-[#07130A]" />
        <div
          className="absolute top-0 left-1/2 -translate-x-1/2 w-[900px] h-[600px] rounded-full opacity-10"
          style={{
            background: "radial-gradient(ellipse at center, #52B788 0%, transparent 70%)",
          }}
        />
      </div>

      <div className="relative z-10 max-w-7xl mx-auto px-6 py-24 grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
        {/* Left — Text */}
        <div>
          {/* Badge */}
          <BlurFade delay={0.1}>
            <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full border border-[#52B788]/30 bg-[#52B788]/5 text-xs text-[#52B788] mb-8">
              <div className="w-1.5 h-1.5 rounded-full bg-[#52B788] animate-pulse" />
              Powered by Machine Learning
            </div>
          </BlurFade>

          {/* Headline */}
          <BlurFade delay={0.2}>
            <h1 className="font-display font-semibold leading-[1.05] mb-6">
              <span className="text-6xl lg:text-7xl xl:text-8xl text-[#C8DCC6] block">
                Detect.
              </span>
              <span className="text-6xl lg:text-7xl xl:text-8xl text-gradient-green block">
                Diagnose.
              </span>
              <span className="text-6xl lg:text-7xl xl:text-8xl text-[#C8DCC6] block">
                Heal.
              </span>
            </h1>
          </BlurFade>

          {/* Subheading */}
          <BlurFade delay={0.35}>
            <p className="text-[#7A9B7E] text-lg lg:text-xl leading-relaxed mb-10 max-w-lg">
              AgroScan delivers enterprise-grade AI plant disease detection through a
              single REST API. Upload a leaf image, receive instant diagnosis and
              treatment protocols.
            </p>
          </BlurFade>

          {/* CTAs */}
          <BlurFade delay={0.5}>
            <div className="flex flex-wrap gap-4">
              <ShimmerButton
                className="text-sm font-medium px-7 py-3.5 rounded-xl"
                shimmerColor="#52B788"
                background="rgba(82, 183, 136, 0.12)"
              >
                <span className="text-[#C8DCC6]">Start Building</span>
                <ArrowRight className="w-4 h-4 text-[#52B788]" />
              </ShimmerButton>

              <a
                href="#how-it-works"
                className="inline-flex items-center gap-2 px-7 py-3.5 rounded-xl border border-[#1C3A22] bg-transparent text-sm text-[#7A9B7E] hover:border-[#2A4D30] hover:text-[#C8DCC6] transition-all duration-300"
              >
                <Scan className="w-4 h-4" />
                See it in action
              </a>
            </div>
          </BlurFade>

          {/* Social proof */}
          <BlurFade delay={0.65}>
            <div className="flex items-center gap-6 mt-12 pt-8 border-t border-[#1C3A22]">
              {[
                { icon: Leaf, value: "38+", label: "Plant Conditions" },
                { icon: Scan, value: "40+", label: "API Endpoints" },
                { icon: FlaskConical, value: "99%", label: "Accuracy" },
              ].map(({ icon: Icon, value, label }) => (
                <div key={label} className="flex items-center gap-2">
                  <Icon className="w-4 h-4 text-[#52B788]" strokeWidth={1.5} />
                  <div>
                    <div className="text-sm font-semibold text-[#C8DCC6]">{value}</div>
                    <div className="text-xs text-[#4A6B52]">{label}</div>
                  </div>
                </div>
              ))}
            </div>
          </BlurFade>
        </div>

        {/* Right — Visualization */}
        <BlurFade delay={0.3} className="flex justify-center lg:justify-end">
          <ScanVisualization />
        </BlurFade>
      </div>

      {/* Scroll indicator */}
      <motion.div
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 2 }}
        className="absolute bottom-8 left-1/2 -translate-x-1/2 flex flex-col items-center gap-2"
      >
        <span className="text-[10px] tracking-widest text-[#4A6B52] uppercase">Scroll</span>
        <motion.div
          animate={{ y: [0, 6, 0] }}
          transition={{ duration: 1.5, repeat: Infinity }}
          className="w-px h-8 bg-gradient-to-b from-[#52B788] to-transparent"
        />
      </motion.div>
    </section>
  );
}
