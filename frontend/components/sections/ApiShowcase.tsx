"use client";

import { useState } from "react";
import { motion, AnimatePresence } from "framer-motion";
import { BlurFade } from "@/components/magicui/blur-fade";
import { BorderBeam } from "@/components/magicui/border-beam";
import { Copy, Check, ChevronRight } from "lucide-react";

interface Endpoint {
  method: "GET" | "POST" | "PUT" | "DELETE";
  path: string;
  description: string;
  response?: string;
  body?: string;
}

const methodColors: Record<string, string> = {
  GET: "#52B788",
  POST: "#C9A227",
  PUT: "#60A5FA",
  DELETE: "#F87171",
};

const endpointGroups = [
  {
    name: "Predictions",
    endpoints: [
      {
        method: "POST" as const,
        path: "/api/predictions/predict/",
        description: "Predict plant disease from image",
        body: `{
  "image": <multipart/file>
}`,
        response: `{
  "disease": "Tomato Early Blight",
  "confidence": 0.94,
  "severity": "moderate",
  "recommendations": [...]
}`,
      },
    ],
  },
  {
    name: "Diseases",
    endpoints: [
      {
        method: "GET" as const,
        path: "/api/diseases/",
        description: "List all diseases in the database",
        response: `{
  "count": 38,
  "results": [{
    "id": "uuid",
    "name": "Early Blight",
    "symptoms": [...],
    "treatments": [...]
  }]
}`,
      },
      {
        method: "GET" as const,
        path: "/api/diseases/{id}/",
        description: "Get detailed disease information",
        response: `{
  "id": "uuid",
  "name": "Early Blight",
  "common_name": "Alternaria",
  "description": "...",
  "symptoms": ["yellowing", ...],
  "images": [...]
}`,
      },
    ],
  },
  {
    name: "Gardens",
    endpoints: [
      {
        method: "GET" as const,
        path: "/api/garden/gardens/",
        description: "List user's gardens",
        response: `{
  "results": [{
    "id": "uuid",
    "name": "Main Garden",
    "location": "Paris",
    "plants_count": 12
  }]
}`,
      },
      {
        method: "POST" as const,
        path: "/api/garden/userplants/",
        description: "Add plant to a garden",
        body: `{
  "plant": "uuid",
  "garden": "uuid",
  "nickname": "My tomato",
  "status": "healthy"
}`,
        response: `{
  "id": "uuid",
  "nickname": "My tomato",
  "status": "healthy",
  "added_at": "2025-04-16"
}`,
      },
    ],
  },
  {
    name: "Diagnostics",
    endpoints: [
      {
        method: "GET" as const,
        path: "/api/diagnostics/diagnostics/",
        description: "List diagnostic history",
        response: `{
  "results": [{
    "id": "uuid",
    "plant": "uuid",
    "disease": "Early Blight",
    "severity": "mild",
    "confidence": 0.87,
    "source": "AI",
    "created_at": "2025-04-15"
  }]
}`,
      },
    ],
  },
  {
    name: "Auth",
    endpoints: [
      {
        method: "POST" as const,
        path: "/api/auth/login/",
        description: "Authenticate user, receive JWT tokens",
        body: `{
  "email": "user@example.com",
  "password": "••••••••"
}`,
        response: `{
  "access": "eyJhbGci...",
  "refresh": "eyJhbGci..."
}`,
      },
    ],
  },
];

export function ApiShowcase() {
  const [activeGroup, setActiveGroup] = useState(0);
  const [activeEndpoint, setActiveEndpoint] = useState(0);
  const [copied, setCopied] = useState(false);
  const [showResponse, setShowResponse] = useState(false);

  const group = endpointGroups[activeGroup];
  const endpoint = group.endpoints[activeEndpoint];

  function handleCopy() {
    const text = endpoint.response || endpoint.body || endpoint.path;
    navigator.clipboard.writeText(text);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  }

  function handleGroupChange(idx: number) {
    setActiveGroup(idx);
    setActiveEndpoint(0);
    setShowResponse(false);
  }

  return (
    <section id="api" className="relative py-32 overflow-hidden">
      <div className="max-w-7xl mx-auto px-6">
        <BlurFade delay={0.05} inView>
          <div className="text-center mb-20">
            <div className="inline-flex items-center gap-2 px-3 py-1.5 rounded-full border border-[#C9A227]/20 bg-[#C9A227]/5 text-xs text-[#C9A227] mb-6">
              REST API Reference
            </div>
            <h2 className="font-display text-5xl lg:text-6xl font-semibold text-[#C8DCC6] mb-4">
              Clean. Predictable.
              <br />
              <span className="text-gradient-gold">A joy to integrate.</span>
            </h2>
            <p className="text-[#7A9B7E] text-lg max-w-lg mx-auto">
              JWT-secured endpoints, consistent JSON responses, and comprehensive
              error codes. Works with any language or framework.
            </p>
          </div>
        </BlurFade>

        <motion.div
          initial={{ opacity: 0, y: 30 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-100px" }}
          transition={{ duration: 0.7, ease: [0.21, 0.47, 0.32, 0.98] }}
        >
          <div className="relative rounded-3xl border border-[#1C3A22] bg-[#070F08] overflow-hidden">
            <BorderBeam colorFrom="#52B788" colorTo="#C9A227" size={300} duration={12} />

            <div className="grid grid-cols-1 lg:grid-cols-4 min-h-[520px]">
              {/* Sidebar — groups */}
              <div className="border-b lg:border-b-0 lg:border-r border-[#1C3A22] p-4">
                <div className="text-[10px] text-[#6B8C71] uppercase tracking-widest mb-3 px-2">
                  Endpoints
                </div>
                <div className="space-y-1">
                  {endpointGroups.map((g, i) => (
                    <button
                      key={g.name}
                      onClick={() => handleGroupChange(i)}
                      className={`w-full flex items-center justify-between px-3 py-2.5 rounded-lg text-sm transition-all duration-200 ${
                        activeGroup === i
                          ? "bg-[#52B788]/10 text-[#52B788] border border-[#52B788]/20"
                          : "text-[#8FBF93] hover:text-[#C8DCC6] hover:bg-[#0C1C0E]"
                      }`}
                    >
                      <span>{g.name}</span>
                      <ChevronRight className="w-3 h-3 opacity-60" />
                    </button>
                  ))}
                </div>

                <div className="mt-6 p-3 rounded-xl border border-[#1C3A22] bg-[#0C1C0E]">
                  <div className="text-[10px] text-[#6B8C71] mb-2">Base URL</div>
                  <code className="text-xs text-[#8FD5A6] font-mono">
                    api.agroscan.io
                  </code>
                </div>
              </div>

              {/* Main panel */}
              <div className="lg:col-span-3 flex flex-col">
                {/* Tab row — endpoints within group */}
                <div className="flex items-center gap-1 p-3 border-b border-[#1C3A22] overflow-x-auto">
                  {group.endpoints.map((ep, i) => (
                    <button
                      key={ep.path}
                      onClick={() => { setActiveEndpoint(i); setShowResponse(false); }}
                      className={`flex items-center gap-2 px-3 py-1.5 rounded-lg text-xs whitespace-nowrap transition-all duration-200 ${
                        activeEndpoint === i
                          ? "bg-[#0C1C0E] text-[#C8DCC6] border border-[#1C3A22]"
                          : "text-[#4A6B52] hover:text-[#7A9B7E]"
                      }`}
                    >
                      <span
                        className="font-mono text-[10px] font-medium"
                        style={{ color: methodColors[ep.method] }}
                      >
                        {ep.method}
                      </span>
                      <span className="font-mono">{ep.path.split("/").slice(-2, -1)[0] || ep.path}</span>
                    </button>
                  ))}
                </div>

                {/* Content */}
                <div className="flex-1 p-6">
                  <AnimatePresence mode="wait">
                    <motion.div
                      key={`${activeGroup}-${activeEndpoint}`}
                      initial={{ opacity: 0, y: 10 }}
                      animate={{ opacity: 1, y: 0 }}
                      exit={{ opacity: 0, y: -10 }}
                      transition={{ duration: 0.3 }}
                    >
                      {/* Endpoint info */}
                      <div className="flex items-center gap-3 mb-6">
                        <span
                          className="font-mono text-sm font-semibold px-2 py-0.5 rounded"
                          style={{
                            color: methodColors[endpoint.method],
                            background: `${methodColors[endpoint.method]}15`,
                          }}
                        >
                          {endpoint.method}
                        </span>
                        <code className="text-sm text-[#C8DCC6] font-mono">{endpoint.path}</code>
                      </div>

                      <p className="text-sm text-[#7A9B7E] mb-6">{endpoint.description}</p>

                      {/* Body / Response toggle */}
                      {(endpoint.body || endpoint.response) && (
                        <div>
                          <div className="flex items-center justify-between mb-3">
                            <div className="flex items-center gap-2">
                              {endpoint.body && (
                                <button
                                  onClick={() => setShowResponse(false)}
                                  className={`text-xs px-3 py-1 rounded-md transition-colors ${
                                    !showResponse
                                      ? "bg-[#1C3A22] text-[#52B788]"
                                      : "text-[#4A6B52] hover:text-[#7A9B7E]"
                                  }`}
                                >
                                  Request body
                                </button>
                              )}
                              {endpoint.response && (
                                <button
                                  onClick={() => setShowResponse(true)}
                                  className={`text-xs px-3 py-1 rounded-md transition-colors ${
                                    showResponse
                                      ? "bg-[#1C3A22] text-[#52B788]"
                                      : "text-[#4A6B52] hover:text-[#7A9B7E]"
                                  }`}
                                >
                                  Response
                                </button>
                              )}
                            </div>

                            <button
                              onClick={handleCopy}
                              className="flex items-center gap-1.5 text-xs text-[#4A6B52] hover:text-[#7A9B7E] transition-colors"
                            >
                              {copied ? (
                                <><Check className="w-3.5 h-3.5 text-[#52B788]" /> Copied</>
                              ) : (
                                <><Copy className="w-3.5 h-3.5" /> Copy</>
                              )}
                            </button>
                          </div>

                          <div className="rounded-xl bg-[#020904] border border-[#1C3A22] p-4 overflow-x-auto">
                            <pre className="text-xs font-mono leading-relaxed">
                              <AnimatePresence mode="wait">
                                <motion.code
                                  key={showResponse ? "response" : "body"}
                                  initial={{ opacity: 0 }}
                                  animate={{ opacity: 1 }}
                                  exit={{ opacity: 0 }}
                                  transition={{ duration: 0.2 }}
                                  className="text-[#7A9B7E]"
                                >
                                  {showResponse ? endpoint.response : (endpoint.body || endpoint.response)}
                                </motion.code>
                              </AnimatePresence>
                            </pre>
                          </div>
                        </div>
                      )}
                    </motion.div>
                  </AnimatePresence>
                </div>
              </div>
            </div>
          </div>
        </motion.div>

        {/* Quick install */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, margin: "-80px" }}
          transition={{ duration: 0.6, delay: 0.1 }}
        >
          <div className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-4">
            {[
              {
                label: "cURL",
                code: `curl -X POST https://api.agroscan.io/api/predictions/predict/ \\
  -H "Authorization: Bearer {token}" \\
  -F "image=@leaf.jpg"`,
              },
              {
                label: "Python",
                code: `import requests

res = requests.post(
  "https://api.agroscan.io/api/predictions/predict/",
  headers={"Authorization": f"Bearer {token}"},
  files={"image": open("leaf.jpg", "rb")}
)`,
              },
              {
                label: "JavaScript",
                code: `const form = new FormData();
form.append("image", file);

const res = await fetch(
  "https://api.agroscan.io/api/predictions/predict/",
  { method: "POST",
    headers: { Authorization: \`Bearer \${token}\` },
    body: form }
);`,
              },
            ].map((snippet) => (
              <div key={snippet.label} className="rounded-2xl border border-[#1C3A22] bg-[#070F08] p-4">
                <div className="text-[10px] text-[#4A6B52] uppercase tracking-widest mb-3">{snippet.label}</div>
                <pre className="text-xs text-[#7A9B7E] font-mono leading-relaxed overflow-x-auto whitespace-pre">
                  <code>{snippet.code}</code>
                </pre>
              </div>
            ))}
          </div>
        </motion.div>
      </div>
    </section>
  );
}
