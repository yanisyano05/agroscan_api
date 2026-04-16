"use client";

import { motion } from "framer-motion";
import { BlurFade } from "@/components/magicui/blur-fade";
import { Camera, Cpu, Pill } from "lucide-react";

const steps = [
  {
    number: "01",
    icon: Camera,
    title: "Capture the leaf",
    description:
      "Your app uploads a plant leaf photo through our secure multipart endpoint. We accept JPEG, PNG, and WebP formats.",
    code: `POST /api/predictions/predict/
Content-Type: multipart/form-data

{
  "image": <leaf.jpg>
}`,
    accent: "#52B788",
  },
  {
    number: "02",
    icon: Cpu,
    title: "AI analyses instantly",
    description:
      "Our ML model processes the image against 38+ known conditions, returning a disease classification with a confidence score in milliseconds.",
    code: `{
  "disease": "Tomato Early Blight",
  "confidence": 0.94,
  "severity": "moderate",
  "plant": "Solanum lycopersicum"
}`,
    accent: "#C9A227",
  },
  {
    number: "03",
    icon: Pill,
    title: "Get treatment plan",
    description:
      "Receive a complete treatment protocol: product recommendations, application schedule, and step-by-step instructions tailored to the disease.",
    code: `{
  "treatments": [{
    "product": "Copper fungicide",
    "interval": "7 days",
    "steps": [...]
  }]
}`,
    accent: "#8FD5A6",
  },
];

export function HowItWorks() {
  return (
    <section id="how-it-works" className="relative py-32 overflow-hidden">
      {/* Background accent */}
      <div className="absolute inset-0 bg-gradient-to-b from-[#07130A] to-[#040C06]" />
      <div
        className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-[800px] h-[400px] rounded-full opacity-5"
        style={{ background: "radial-gradient(ellipse, #52B788 0%, transparent 70%)" }}
      />

      <div className="relative z-10 max-w-7xl mx-auto px-6">
        {/* Header */}
        <BlurFade delay={0.05} inView>
          <div className="text-center mb-24">
            <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full border border-[#C9A227]/20 bg-[#C9A227]/5 text-xs text-[#C9A227] mb-6">
              Developer Experience
            </div>
            <h2 className="font-display text-5xl lg:text-6xl font-semibold text-[#C8DCC6] mb-4">
              Three calls.
              <br />
              <span className="text-gradient-gold">Full diagnosis.</span>
            </h2>
            <p className="text-[#7A9B7E] text-lg max-w-lg mx-auto">
              AgroScan is designed for developers. Clean REST API, predictable
              responses, and comprehensive documentation.
            </p>
          </div>
        </BlurFade>

        {/* Steps */}
        <div className="relative">
          {/* Connecting line */}
          <div className="hidden lg:block absolute top-1/2 left-0 right-0 h-px bg-gradient-to-r from-transparent via-[#1C3A22] to-transparent -translate-y-1/2 z-0" />

          <div className="grid grid-cols-1 lg:grid-cols-3 gap-8 relative z-10">
            {steps.map((step, i) => (
              <BlurFade key={step.number} delay={0.1 + i * 0.15} inView>
                <motion.div
                  whileHover={{ y: -6 }}
                  transition={{ duration: 0.3 }}
                  className="relative group"
                >
                  {/* Card */}
                  <div className="rounded-2xl border border-[#1C3A22] bg-[#0C1C0E] p-6 overflow-hidden">
                    {/* Top: number + icon */}
                    <div className="flex items-start justify-between mb-6">
                      <span
                        className="font-display text-6xl font-light opacity-20 leading-none"
                        style={{ color: step.accent }}
                      >
                        {step.number}
                      </span>
                      <div
                        className="w-10 h-10 rounded-xl flex items-center justify-center border"
                        style={{ borderColor: `${step.accent}30`, background: `${step.accent}10` }}
                      >
                        <step.icon className="w-5 h-5" style={{ color: step.accent }} strokeWidth={1.5} />
                      </div>
                    </div>

                    {/* Text */}
                    <h3 className="font-display text-2xl font-semibold text-[#C8DCC6] mb-3">
                      {step.title}
                    </h3>
                    <p className="text-sm text-[#7A9B7E] leading-relaxed mb-6">
                      {step.description}
                    </p>

                    {/* Code block */}
                    <div className="code-block p-4 rounded-xl overflow-x-auto">
                      <pre className="text-xs text-[#7A9B7E] leading-relaxed font-mono whitespace-pre">
                        <code>
                          {step.code.split("\n").map((line, li) => {
                            const isKey = line.includes('":');
                            const isComment = line.startsWith("POST") || line.startsWith("Content-Type");
                            return (
                              <span key={li} className="block">
                                {isComment ? (
                                  <span className="text-[#52B788]">{line}</span>
                                ) : isKey ? (
                                  <span>
                                    <span className="text-[#8FD5A6]">{line.split(":")[0]}</span>
                                    <span className="text-[#7A9B7E]">:</span>
                                    <span className="text-[#C9A227]">{line.split(":").slice(1).join(":")}</span>
                                  </span>
                                ) : (
                                  <span>{line}</span>
                                )}
                              </span>
                            );
                          })}
                        </code>
                      </pre>
                    </div>

                    {/* Hover glow */}
                    <div
                      className="absolute inset-0 opacity-0 group-hover:opacity-5 transition-opacity duration-500 rounded-2xl"
                      style={{ background: step.accent }}
                    />
                  </div>

                  {/* Arrow connector for desktop */}
                  {i < steps.length - 1 && (
                    <div className="hidden lg:flex absolute top-1/2 -right-4 transform -translate-y-1/2 z-20 items-center">
                      <div
                        className="w-8 h-px"
                        style={{ background: `${step.accent}40` }}
                      />
                      <div
                        className="w-0 h-0 border-t-[5px] border-t-transparent border-b-[5px] border-b-transparent border-l-[8px]"
                        style={{ borderLeftColor: `${step.accent}60` }}
                      />
                    </div>
                  )}
                </motion.div>
              </BlurFade>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
