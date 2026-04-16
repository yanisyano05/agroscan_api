"use client";

import { motion } from "framer-motion";
import { BlurFade } from "@/components/magicui/blur-fade";
import { AlertCircle, CheckCircle2, MinusCircle } from "lucide-react";

const diseases = [
  { name: "Tomato Early Blight", plant: "Solanum lycopersicum", severity: "moderate", confidence: 94, color: "#F97316" },
  { name: "Apple Scab", plant: "Malus domestica", severity: "mild", confidence: 87, color: "#52B788" },
  { name: "Grape Black Rot", plant: "Vitis vinifera", severity: "severe", confidence: 91, color: "#F87171" },
  { name: "Corn Common Rust", plant: "Zea mays", severity: "mild", confidence: 89, color: "#52B788" },
  { name: "Pepper Bacterial Spot", plant: "Capsicum annuum", severity: "moderate", confidence: 82, color: "#F97316" },
  { name: "Potato Late Blight", plant: "Solanum tuberosum", severity: "severe", confidence: 97, color: "#F87171" },
  { name: "Cherry Powdery Mildew", plant: "Prunus avium", severity: "mild", confidence: 78, color: "#52B788" },
  { name: "Strawberry Leaf Scorch", plant: "Fragaria × ananassa", severity: "moderate", confidence: 85, color: "#F97316" },
];

const severityConfig = {
  mild: { icon: CheckCircle2, label: "Mild", color: "#52B788" },
  moderate: { icon: MinusCircle, label: "Moderate", color: "#F97316" },
  severe: { icon: AlertCircle, label: "Severe", color: "#F87171" },
};

export function DiseaseShowcase() {
  return (
    <section className="relative py-32 overflow-hidden">
      <div className="absolute inset-0 bg-gradient-to-b from-[#040C06] to-[#07130A]" />

      <div className="relative z-10 max-w-7xl mx-auto px-6">
        <BlurFade delay={0.05} inView>
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-16 items-center">
            {/* Left */}
            <div>
              <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full border border-[#52B788]/20 bg-[#52B788]/5 text-xs text-[#52B788] mb-6">
                Disease Intelligence
              </div>
              <h2 className="font-display text-5xl lg:text-6xl font-semibold text-[#C8DCC6] mb-6 leading-tight">
                38+ conditions.
                <br />
                <span className="text-gradient-green">Zero guesswork.</span>
              </h2>
              <p className="text-[#7A9B7E] text-lg leading-relaxed mb-8">
                Our database covers the most common and destructive plant diseases across
                all major crop categories — with symptoms, treatment protocols, and
                photographic references for each condition.
              </p>

              <div className="space-y-3">
                {["Tomatoes, Apples, Corn, Grapes", "Peppers, Potatoes, Cherries", "Strawberries, Oranges & more"].map((text, i) => (
                  <div key={i} className="flex items-center gap-3">
                    <div className="w-1.5 h-1.5 rounded-full bg-[#52B788]" />
                    <span className="text-sm text-[#7A9B7E]">{text}</span>
                  </div>
                ))}
              </div>

              <div className="mt-8 pt-8 border-t border-[#1C3A22] grid grid-cols-3 gap-4">
                {[
                  { value: "38+", label: "Conditions" },
                  { value: "12", label: "Plant species" },
                  { value: "JSON", label: "Response format" },
                ].map((s) => (
                  <div key={s.label}>
                    <div className="font-display text-3xl font-semibold text-[#52B788]">{s.value}</div>
                    <div className="text-xs text-[#4A6B52]">{s.label}</div>
                  </div>
                ))}
              </div>
            </div>

            {/* Right — scrolling disease cards */}
            <div className="relative h-[480px] overflow-hidden">
              {/* Gradient masks */}
              <div className="absolute top-0 left-0 right-0 h-16 bg-gradient-to-b from-[#07130A] to-transparent z-10" />
              <div className="absolute bottom-0 left-0 right-0 h-16 bg-gradient-to-t from-[#07130A] to-transparent z-10" />

              <motion.div
                animate={{ y: [0, -diseases.length * 64] }}
                transition={{
                  duration: diseases.length * 2.5,
                  repeat: Infinity,
                  ease: "linear",
                }}
                className="space-y-2"
              >
                {[...diseases, ...diseases].map((disease, i) => {
                  const sev = severityConfig[disease.severity as keyof typeof severityConfig];
                  const Icon = sev.icon;
                  return (
                    <div
                      key={`${disease.name}-${i}`}
                      className="flex items-center gap-4 p-4 rounded-xl border border-[#1C3A22] bg-[#0C1C0E] group hover:border-[#2A4D30] transition-colors duration-300"
                    >
                      {/* Severity indicator */}
                      <div
                        className="w-8 h-8 rounded-lg flex items-center justify-center flex-shrink-0"
                        style={{ background: `${sev.color}15` }}
                      >
                        <Icon className="w-4 h-4" style={{ color: sev.color }} strokeWidth={1.5} />
                      </div>

                      <div className="flex-1 min-w-0">
                        <div className="text-sm text-[#C8DCC6] font-medium truncate">{disease.name}</div>
                        <div className="text-xs text-[#4A6B52] italic truncate">{disease.plant}</div>
                      </div>

                      {/* Severity + confidence */}
                      <div className="flex items-center gap-3 flex-shrink-0">
                        <span className="text-xs px-2 py-0.5 rounded-full" style={{ color: sev.color, background: `${sev.color}15` }}>
                          {sev.label}
                        </span>
                        <span className="text-xs font-mono" style={{ color: disease.color }}>
                          {disease.confidence}%
                        </span>
                      </div>
                    </div>
                  );
                })}
              </motion.div>
            </div>
          </div>
        </BlurFade>
      </div>
    </section>
  );
}
