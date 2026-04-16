import { Navbar } from "@/components/layout/Navbar";
import { Footer } from "@/components/layout/Footer";
import { Hero } from "@/components/sections/Hero";
import { Features } from "@/components/sections/Features";
import { HowItWorks } from "@/components/sections/HowItWorks";
import { DiseaseShowcase } from "@/components/sections/DiseaseShowcase";
import { Stats } from "@/components/sections/Stats";
import { ApiShowcase } from "@/components/sections/ApiShowcase";
import { CTA } from "@/components/sections/CTA";

export default function Home() {
  return (
    <main className="min-h-screen">
      <Navbar />
      <Hero />

      <div className="divider max-w-7xl mx-auto" />

      <Features />

      <div className="divider max-w-7xl mx-auto" />

      <HowItWorks />

      <div className="divider max-w-7xl mx-auto" />

      <DiseaseShowcase />

      <Stats />

      <div className="divider max-w-7xl mx-auto" />

      <ApiShowcase />

      <CTA />

      <Footer />
    </main>
  );
}
