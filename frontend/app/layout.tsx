import type { Metadata } from "next";
import { Cormorant_Garamond, DM_Sans, JetBrains_Mono } from "next/font/google";
import "./globals.css";

const cormorant = Cormorant_Garamond({
  variable: "--font-cormorant",
  subsets: ["latin"],
  weight: ["300", "400", "500", "600", "700"],
  display: "swap",
});

const dmSans = DM_Sans({
  variable: "--font-dm-sans",
  subsets: ["latin"],
  weight: ["300", "400", "500", "600"],
  display: "swap",
});

const jetbrains = JetBrains_Mono({
  variable: "--font-jetbrains",
  subsets: ["latin"],
  weight: ["400", "500"],
  display: "swap",
});

export const metadata: Metadata = {
  title: "AgroScan — AI Plant Disease Detection API",
  description:
    "Detect, diagnose and heal your plants with AI. AgroScan provides an enterprise-grade REST API for plant disease detection, garden management, and treatment recommendations.",
  keywords: ["plant disease detection", "AI agriculture", "plant health API", "agritech"],
  openGraph: {
    title: "AgroScan — AI Plant Disease Detection",
    description: "Enterprise-grade AI API for plant health monitoring and disease diagnosis.",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${cormorant.variable} ${dmSans.variable} ${jetbrains.variable} h-full`}
    >
      <body className="min-h-full flex flex-col noise">{children}</body>
    </html>
  );
}
