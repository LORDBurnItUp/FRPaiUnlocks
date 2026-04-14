"use client";

import { motion } from "framer-motion";

const agents = [
  { id: "A-01", name: "Gravity-Hermes", status: "Active", uptime: "99.9%", task: "Executing 24/7 B.L.A.S.T Loop" },
  { id: "A-02", name: "Tier-1 Memory", status: "Active", uptime: "100%", task: "SQLite Core Fact Sync" },
  { id: "A-03", name: "Tier-2 Semantic", status: "Syncing", uptime: "98.5%", task: "Pinecone Embedding" },
  { id: "A-04", name: "Affiliate Drone", status: "Idle", uptime: "100%", task: "Awaiting Market Signals" },
  { id: "A-05", name: "SEO Strategist", status: "Active", uptime: "100%", task: "Deploying Content Meta & Ranking Strategy" }
];

const importantTasks = [
  { name: "[System] Daily YouTube Scrape", progress: 100, color: "bg-cyan-400" },
  { name: "[Execution] Blueprint Payload Generation", progress: 65, color: "bg-blue-500" },
  { name: "[Memory] Rolling Summary Compaction", progress: 30, color: "bg-purple-500" }
];

export default function CommandCenterDashboard() {
  return (
    <div className="min-h-screen bg-[#050505] text-white p-8 font-sans overflow-hidden relative">
      
      {/* Background Ambience */}
      <div className="absolute top-[-20%] left-[-10%] w-[50%] h-[50%] bg-cyan-900/20 blur-[150px] rounded-full pointer-events-none" />
      <div className="absolute bottom-[-20%] right-[-10%] w-[50%] h-[50%] bg-blue-900/20 blur-[150px] rounded-full pointer-events-none" />

      {/* Header */}
      <header className="flex justify-between items-end border-b border-white/10 pb-6 mb-8 relative z-10">
        <div>
          <h1 className="text-4xl md:text-5xl font-black tracking-tighter uppercase">Mission Control</h1>
          <p className="text-cyan-400 font-mono tracking-widest text-sm mt-2 flex items-center gap-2">
            <span className="w-2 h-2 rounded-full bg-cyan-400 animate-pulse"></span>
            SYSTEM ONLINE // ALL CHANNELS ENCRYPTED
          </p>
        </div>
        <div className="text-right font-mono text-white/50 text-xs hidden md:block">
          <p>GRAVITY CLAW CLUSTER</p>
          <p>LATENCY: 12ms</p>
        </div>
      </header>

      {/* Grid Layout */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8 relative z-10">
        
        {/* Left Column: Agent Fleet */}
        <motion.div 
          initial={{ opacity: 0, x: -20 }} 
          animate={{ opacity: 1, x: 0 }}
          className="col-span-1 lg:col-span-2 flex flex-col gap-8"
        >
          {/* Main Visual Placeholder replacing Sphere for now / Title */}
          <div className="relative w-full h-64 bg-white/5 border border-white/10 rounded-2xl overflow-hidden flex items-center justify-center group cursor-pointer hover:border-cyan-500/50 transition-colors">
            <div className="absolute inset-0 bg-gradient-to-r from-transparent via-cyan-500/5 to-transparent flex translate-x-[-100%] group-hover:animate-[shimmer_2s_infinite]" />
            <h2 className="text-2xl font-bold tracking-widest uppercase text-white/20 group-hover:text-cyan-400 transition-colors duration-500">
               [ 4D Core Intelligence Sphere Render Pending Feed ]
            </h2>
          </div>

          <div className="bg-white/5 border border-white/10 rounded-2xl p-6 backdrop-blur-sm">
            <h3 className="text-xl font-bold mb-6 tracking-wide uppercase border-b border-white/10 pb-4">Agent Fleet Deployment</h3>
            <div className="overflow-x-auto">
              <table className="w-full text-left border-collapse">
                <thead>
                  <tr className="text-white/40 font-mono text-xs tracking-widest uppercase border-b border-white/10">
                    <th className="pb-3 pl-2">ID</th>
                    <th className="pb-3">Codename</th>
                    <th className="pb-3">Status</th>
                    <th className="pb-3">Current Assignment</th>
                    <th className="pb-3 text-right pr-2">Uptime</th>
                  </tr>
                </thead>
                <tbody className="font-mono text-sm group">
                  {agents.map((agent, i) => (
                    <tr key={agent.id} className="border-b border-white/5 hover:bg-white/5 transition-colors">
                      <td className="py-4 pl-2 text-white/60">{agent.id}</td>
                      <td className="py-4 font-semibold text-white/90">{agent.name}</td>
                      <td className="py-4">
                        <span className={`px-2 py-1 rounded-md text-xs tracking-wider ${agent.status === 'Active' ? 'bg-cyan-500/20 text-cyan-400' : agent.status === 'Syncing' ? 'bg-yellow-500/20 text-yellow-400' : 'bg-white/10 text-white/50'}`}>
                          {agent.status}
                        </span>
                      </td>
                      <td className="py-4 text-white/60 truncate max-w-xs">{agent.task}</td>
                      <td className="py-4 text-right pr-2 text-white/50">{agent.uptime}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </motion.div>

        {/* Right Column: Active Tasks & Metrics */}
        <motion.div 
          initial={{ opacity: 0, x: 20 }} 
          animate={{ opacity: 1, x: 0 }}
          transition={{ delay: 0.1 }}
          className="col-span-1 flex flex-col gap-8"
        >
          {/* Tasks Context */}
          <div className="bg-white/5 border border-white/10 rounded-2xl p-6 backdrop-blur-sm">
            <h3 className="text-xl font-bold mb-6 tracking-wide uppercase border-b border-white/10 pb-4">Live Execution Threads</h3>
            
            <div className="flex flex-col gap-6">
              {importantTasks.map((task, idx) => (
                <div key={idx} className="flex flex-col gap-2">
                  <div className="flex justify-between font-mono text-xs uppercase tracking-wide">
                    <span className="text-white/80 shrink truncate pr-4">{task.name}</span>
                    <span className="text-white/40">{task.progress}%</span>
                  </div>
                  <div className="h-1.5 w-full bg-white/10 rounded-full overflow-hidden">
                    <motion.div 
                      initial={{ width: 0 }}
                      animate={{ width: `${task.progress}%` }}
                      transition={{ duration: 1.5, ease: "circOut" }}
                      className={`h-full rounded-full ${task.color} shadow-[0_0_10px_currentColor]`} 
                    />
                  </div>
                </div>
              ))}
            </div>
          </div>

          {/* Memory Integrity Visualizer */}
          <div className="bg-white/5 border border-white/10 rounded-2xl p-6 backdrop-blur-sm grow flex flex-col">
            <h3 className="text-xl font-bold mb-6 tracking-wide uppercase border-b border-white/10 pb-4">Memory Core Integrity</h3>
            
            <div className="grid grid-cols-2 gap-4 grow">
              <div className="bg-black/50 border border-white/5 rounded-xl p-4 flex flex-col items-center justify-center text-center group hover:border-cyan-500/30 transition-colors">
                <span className="text-4xl block mb-2 group-hover:scale-110 transition-transform">🗄️</span>
                <span className="text-xs font-mono text-white/50 uppercase tracking-widest">Tier 1 SQLite</span>
                <span className="text-xl font-black mt-1 text-cyan-400">Stable</span>
              </div>
              <div className="bg-black/50 border border-white/5 rounded-xl p-4 flex flex-col items-center justify-center text-center group hover:border-purple-500/30 transition-colors">
                <span className="text-4xl block mb-2 group-hover:scale-110 transition-transform">🌐</span>
                <span className="text-xs font-mono text-white/50 uppercase tracking-widest">Tier 2 Vectors</span>
                <span className="text-xl font-black mt-1 text-purple-400">Matched</span>
              </div>
              <div className="col-span-2 bg-black/50 border border-white/5 rounded-xl p-4 flex flex-col items-center justify-center text-center group hover:border-blue-500/30 transition-colors">
                <span className="text-4xl block mb-2 group-hover:scale-110 transition-transform">📊</span>
                <span className="text-xs font-mono text-white/50 uppercase tracking-widest">Tier 3 Data Store Logs</span>
                <span className="text-xl font-black mt-1 text-blue-400 mt-2">1,248 Transactions</span>
              </div>
            </div>
          </div>

        </motion.div>
      </div>
    </div>
  );
}
