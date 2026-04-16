"use client";

import { useState, useEffect } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { Leaf, Menu, X } from "lucide-react";

const navLinks = [
  { href: "#features", label: "Features" },
  { href: "#how-it-works", label: "How it works" },
  { href: "#api", label: "API" },
  { href: "#stats", label: "Stats" },
];

export function Navbar() {
  const [scrolled, setScrolled] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);

  useEffect(() => {
    const handler = () => setScrolled(window.scrollY > 40);
    window.addEventListener("scroll", handler, { passive: true });
    return () => window.removeEventListener("scroll", handler);
  }, []);

  return (
    <motion.nav
      initial={{ y: -80, opacity: 0 }}
      animate={{ y: 0, opacity: 1 }}
      transition={{ duration: 0.8, ease: [0.21, 0.47, 0.32, 0.98] }}
      className={`fixed top-0 left-0 right-0 z-50 transition-all duration-500 ${
        scrolled ? "glass-navbar py-3" : "py-5"
      }`}
    >
      <div className="max-w-7xl mx-auto px-6 flex items-center justify-between">
        {/* Logo */}
        <a href="#" className="flex items-center gap-2.5 group">
          <div className="relative w-8 h-8 flex items-center justify-center rounded-lg border border-[#2A4D30] bg-[#0C1C0E] group-hover:border-[#52B788] transition-colors duration-300">
            <Leaf className="w-4 h-4 text-[#52B788]" strokeWidth={1.5} />
            <div className="absolute inset-0 rounded-lg bg-[#52B788] opacity-0 group-hover:opacity-10 transition-opacity duration-300" />
          </div>
          <span className="font-display text-xl font-semibold tracking-wide text-[#C8DCC6]">
            Agro<span className="text-[#52B788]">Scan</span>
          </span>
        </a>

        {/* Desktop nav */}
        <div className="hidden md:flex items-center gap-8">
          {navLinks.map((link) => (
            <a
              key={link.href}
              href={link.href}
              className="text-sm text-[#7A9B7E] hover:text-[#C8DCC6] transition-colors duration-200 tracking-wide"
            >
              {link.label}
            </a>
          ))}
        </div>

        {/* CTA */}
        <div className="hidden md:flex items-center gap-3">
          <a
            href="#api"
            className="text-sm text-[#7A9B7E] hover:text-[#52B788] transition-colors duration-200 px-4 py-2"
          >
            Documentation
          </a>
          <a
            href="#get-started"
            className="group relative inline-flex items-center gap-2 px-5 py-2.5 rounded-xl border border-[#52B788] bg-[#52B788]/10 text-sm text-[#52B788] hover:bg-[#52B788]/20 transition-all duration-300 overflow-hidden"
          >
            <span className="absolute inset-0 opacity-0 group-hover:opacity-100 transition-opacity duration-300 bg-gradient-to-r from-[#52B788]/0 via-[#52B788]/10 to-[#52B788]/0 animate-shimmer" />
            Get API Access
          </a>
        </div>

        {/* Mobile hamburger */}
        <button
          className="md:hidden p-2 text-[#7A9B7E] hover:text-[#C8DCC6]"
          onClick={() => setMenuOpen(!menuOpen)}
          aria-label="Toggle menu"
        >
          {menuOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
        </button>
      </div>

      {/* Mobile menu */}
      <AnimatePresence>
        {menuOpen && (
          <motion.div
            initial={{ height: 0, opacity: 0 }}
            animate={{ height: "auto", opacity: 1 }}
            exit={{ height: 0, opacity: 0 }}
            transition={{ duration: 0.3 }}
            className="md:hidden glass-navbar border-t border-[#1C3A22] overflow-hidden"
          >
            <div className="max-w-7xl mx-auto px-6 py-4 flex flex-col gap-4">
              {navLinks.map((link) => (
                <a
                  key={link.href}
                  href={link.href}
                  onClick={() => setMenuOpen(false)}
                  className="text-sm text-[#7A9B7E] hover:text-[#C8DCC6] transition-colors py-2"
                >
                  {link.label}
                </a>
              ))}
              <a
                href="#get-started"
                onClick={() => setMenuOpen(false)}
                className="inline-flex items-center justify-center gap-2 px-5 py-2.5 rounded-xl border border-[#52B788] bg-[#52B788]/10 text-sm text-[#52B788]"
              >
                Get API Access
              </a>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </motion.nav>
  );
}
