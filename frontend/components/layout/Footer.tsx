import { Leaf, GitBranch, X, Mail } from "lucide-react";

const footerLinks = {
  Product: ["Features", "API Reference", "Pricing", "Changelog"],
  Developers: ["Documentation", "SDKs", "Open Source", "Status"],
  Company: ["About", "Blog", "Careers", "Contact"],
};

export function Footer() {
  return (
    <footer className="relative border-t border-[#1C3A22] bg-[#020904] py-20">
      <div className="max-w-7xl mx-auto px-6">
        <div className="grid grid-cols-2 md:grid-cols-5 gap-12 mb-16">
          {/* Brand */}
          <div className="col-span-2">
            <div className="flex items-center gap-2.5 mb-4">
              <div className="w-8 h-8 flex items-center justify-center rounded-lg border border-[#2A4D30] bg-[#0C1C0E]">
                <Leaf className="w-4 h-4 text-[#52B788]" strokeWidth={1.5} />
              </div>
              <span className="font-display text-xl font-semibold tracking-wide text-[#C8DCC6]">
                Agro<span className="text-[#52B788]">Scan</span>
              </span>
            </div>
            <p className="text-sm text-[#4A6B52] leading-relaxed mb-6 max-w-xs">
              AI-powered plant disease detection API. From leaf image to treatment
              protocol in milliseconds.
            </p>
            <div className="flex items-center gap-3">
              {[
                { icon: GitBranch, href: "https://github.com/yanisyano05/agroscan_api" },
                { icon: X, href: "#" },
                { icon: Mail, href: "mailto:contact@agroscan.io" },
              ].map(({ icon: Icon, href }) => (
                <a
                  key={href}
                  href={href}
                  className="w-8 h-8 rounded-lg border border-[#1C3A22] flex items-center justify-center text-[#4A6B52] hover:text-[#52B788] hover:border-[#52B788]/40 transition-colors duration-200"
                >
                  <Icon className="w-3.5 h-3.5" />
                </a>
              ))}
            </div>
          </div>

          {/* Links */}
          {Object.entries(footerLinks).map(([category, links]) => (
            <div key={category}>
              <h4 className="text-xs text-[#C8DCC6] font-medium tracking-widest uppercase mb-4">
                {category}
              </h4>
              <ul className="space-y-2.5">
                {links.map((link) => (
                  <li key={link}>
                    <a
                      href="#"
                      className="text-sm text-[#4A6B52] hover:text-[#7A9B7E] transition-colors duration-200"
                    >
                      {link}
                    </a>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>

        {/* Bottom */}
        <div className="pt-8 border-t border-[#1C3A22] flex flex-col sm:flex-row items-center justify-between gap-4">
          <p className="text-xs text-[#4A6B52]">
            © 2026 AgroScan. Built for the future of agriculture.
          </p>
          <div className="flex items-center gap-6">
            {["Privacy", "Terms", "Cookies"].map((item) => (
              <a
                key={item}
                href="#"
                className="text-xs text-[#4A6B52] hover:text-[#7A9B7E] transition-colors duration-200"
              >
                {item}
              </a>
            ))}
          </div>
        </div>
      </div>
    </footer>
  );
}
