import React from 'react';

export default function Home() {
  return (
    <div className="min-h-screen bg-[#0a0a0a] text-white font-sans selection:bg-amber-500 selection:text-black">
      {/* Navigation */}
      <nav className="fixed top-0 w-full z-50 bg-black/50 backdrop-blur-md border-b border-white/10">
        <div className="max-w-7xl mx-auto px-6 h-20 flex items-center justify-between">
          <div className="text-2xl font-bold tracking-tighter bg-gradient-to-r from-amber-200 to-amber-500 bg-clip-text text-transparent">
            KINGS DRIVEN
          </div>
          <div className="hidden md:flex gap-8 text-sm font-medium text-zinc-400">
            <a href="#vision" className="hover:text-amber-400 transition-colors">VISION</a>
            <a href="#services" className="hover:text-amber-400 transition-colors">SERVICES</a>
            <a href="/lead-intel" className="hover:text-amber-400 transition-colors">INTELLIGENCE</a>
            <a href="/mission-control" className="hover:text-amber-400 transition-colors">MISSION CONTROL</a>
            <a href="/outreach" className="hover:text-amber-400 transition-colors">OUTREACH</a>
            <a href="/seo-command" className="hover:text-amber-400 transition-colors">SEO</a>
          </div>
          <button className="px-6 py-2 bg-white text-black text-sm font-bold rounded-full hover:bg-amber-400 transition-all duration-300">
            STRATEGY CALL
          </button>
        </div>
      </nav>

      <main>
        {/* Hero Section */}
        <section className="relative pt-40 pb-32 px-6 overflow-hidden">
          <div className="absolute top-0 left-1/2 -translate-x-1/2 w-full h-full pointer-events-none">
            <div className="absolute top-0 left-1/2 -translate-x-1/2 w-[800px] h-[500px] bg-amber-500/10 rounded-full blur-[120px]" />
          </div>
          
          <div className="max-w-7xl mx-auto text-center relative z-10">
            <div className="inline-block px-4 py-1.5 mb-8 rounded-full border border-amber-500/20 bg-amber-500/5 text-xs font-bold tracking-widest text-amber-400 uppercase">
              Exclusive for Sovereigns & Billionaires
            </div>
            <h1 className="text-6xl md:text-8xl font-bold tracking-tight mb-8 leading-[0.9]">
              BECAUSE MILLIONAIRES <span className="text-zinc-600">GRIND</span><br />
              BILLIONAIRES <span className="text-amber-400 italic">OPTIMIZE.</span>
            </h1>
            <p className="max-w-2xl mx-auto text-xl text-zinc-400 mb-12">
              Kings Driven is an elite AI Development & Performance Marketing Agency targeting the top 0.1%. We build sovereign intelligence systems and hyper-scale marketing machines that turn dominance into a default state.
            </p>
            <div className="flex flex-col sm:flex-row gap-4 justify-center">
              <button className="px-10 py-5 bg-amber-500 text-black font-black text-lg rounded-xl hover:scale-105 transition-transform">
                DEPLOY INTELLIGENCE
              </button>
              <a href="/outreach" className="px-10 py-5 bg-zinc-900 border border-white/10 text-white font-bold text-lg rounded-xl hover:bg-zinc-800 transition-colors inline-block">
                VIEW INTELLIGENCE
              </a>
            </div>
          </div>
        </section>

        {/* Services Section */}
        <section id="services" className="py-32 px-6 bg-zinc-950/50">
          <div className="max-w-7xl mx-auto">
            <div className="grid grid-cols-1 md:grid-cols-2 gap-12">
              <div className="p-12 rounded-3xl bg-zinc-900/50 border border-white/5 hover:border-amber-500/30 transition-all group">
                <div className="w-16 h-16 bg-amber-500/10 rounded-2xl flex items-center justify-center mb-8 group-hover:bg-amber-500 transition-colors">
                  <svg className="w-8 h-8 text-amber-500 group-hover:text-black" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M13 10V3L4 14h7v7l9-11h-7z" /></svg>
                </div>
                <h3 className="text-3xl font-bold mb-4">AI DEVELOPMENT</h3>
                <p className="text-zinc-400 text-lg leading-relaxed">
                  Bespoke LLMs, proprietary RAG pipelines, and automated agent swarms tailored for multi-billion dollar family offices and state funds.
                </p>
              </div>
              
              <div className="p-12 rounded-3xl bg-zinc-900/50 border border-white/5 hover:border-amber-500/30 transition-all group">
                <div className="w-16 h-16 bg-amber-500/10 rounded-2xl flex items-center justify-center mb-8 group-hover:bg-amber-500 transition-colors">
                  <svg className="w-8 h-8 text-amber-500 group-hover:text-black" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path strokeLinecap="round" strokeLinejoin="round" strokeWidth="2" d="M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z" /></svg>
                </div>
                <h3 className="text-3xl font-bold mb-4">PERFORMANCE MARKETING</h3>
                <p className="text-zinc-400 text-lg leading-relaxed">
                  Precision-targeted campaigns for UHNWIs. We don't chase clicks; we capture market share using AI-driven narrative control and lead extraction.
                </p>
              </div>
            </div>
          </div>
        </section>

        {/* Closing CTA */}
        <section className="py-40 px-6 text-center">
          <h2 className="text-5xl md:text-7xl font-bold mb-12 tracking-tight">READY TO LEAVE THE <br/><span className="text-zinc-600">GRIND</span> BEHIND?</h2>
          <div className="flex justify-center">
            <a href="mailto:elite@kingsdrippingswag.io" className="text-2xl font-bold border-b-2 border-amber-500 pb-2 hover:text-amber-400 transition-all">
              ENQUIRE PRIVATELY →
            </a>
          </div>
        </section>
      </main>

      <footer className="py-20 border-t border-white/5 px-6">
        <div className="max-w-7xl mx-auto flex flex-col md:flex-row justify-between items-center gap-8">
          <div className="text-xl font-bold tracking-tighter opacity-50">KINGS DRIVEN</div>
          <div className="text-zinc-500 text-sm">© 2026 KINGS DRIVEN. ALL RIGHTS RESERVED. DUBAI, UAE.</div>
          <div className="flex gap-6 grayscale opacity-50">
            {/* Social Icons Mock */}
            <div className="w-5 h-5 bg-white rounded-full" />
            <div className="w-5 h-5 bg-white rounded-full" />
            <div className="w-5 h-5 bg-white rounded-full" />
          </div>
        </div>
      </footer>
    </div>
  );
}
