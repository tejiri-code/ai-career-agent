"use client";

export default function LoadingState() {
    return (
        <div className="min-h-[70vh] flex flex-col items-center justify-center relative">
            <div className="absolute top-1/2 left-1/2 -translate-x-1/2 -translate-y-1/2 w-80 h-80 bg-indigo-500/10 rounded-full blur-[120px] pointer-events-none animate-pulse" />

            <div className="relative mb-12">
                {/* Outer ring */}
                <div className="w-32 h-32 rounded-full border-2 border-white/5 animate-pulse" />

                {/* Spinning rings */}
                <div className="absolute inset-0 w-32 h-32 rounded-full border-t-2 border-indigo-500 animate-spin" />
                <div className="absolute inset-2 w-28 h-28 rounded-full border-r-2 border-cyan-400 animate-spin" style={{ animationDirection: 'reverse', animationDuration: '3s' }} />

                {/* Inner pulse */}
                <div className="absolute inset-6 w-20 h-20 rounded-full bg-gradient-to-br from-indigo-500 to-cyan-400 opacity-20 animate-pulse-glow" />

                {/* Center icon */}
                <div className="absolute inset-0 flex items-center justify-center text-4xl group">
                    <span className="animate-bounce">🤖</span>
                </div>
            </div>

            <h2 className="text-3xl font-black text-white mb-4 tracking-tight glow-headline">
                Initializing <span className="gradient-text">Analysis</span>
            </h2>

            <p className="text-[var(--muted)] text-sm mb-12 font-medium tracking-wide uppercase">
                Sequential validation in progress...
            </p>

            <div className="w-full max-w-xl px-4">
                <AgentProgress />
            </div>
        </div>
    );
}

function AgentProgress() {
    const agents = [
        { name: "Parser Agent", status: "Reading CV / Portfolios", icon: "📑" },
        { name: "Context Agent", status: "Analyzing Role Dynamics", icon: "🎯" },
        { name: "Skill Matcher", status: "Cross-referencing Expertise", icon: "🔍" },
        { name: "Fixer Agent", status: "Generating STAR Optimizations", icon: "✨" },
        { name: "Risk Auditor", status: "Identifying Red Flags", icon: "🕵️" },
        { name: "Growth Agent", status: "Mapping Development Path", icon: "🗺️" },
        { name: "Coach Agent", status: "Preparing Interview Strategies", icon: "🎤" },
        { name: "Final Review", status: "Consolidating High-Fluff Insights", icon: "💎" },
    ];

    return (
        <div className="grid sm:grid-cols-2 gap-4">
            {agents.map((agent, index) => (
                <div
                    key={agent.name}
                    className="glass-card p-4 flex items-center gap-4 animate-fade-in group border-white/5 hover:border-indigo-500/20"
                    style={{ animationDelay: `${index * 0.4}s` }}
                >
                    <div className="w-10 h-10 rounded-xl bg-white/5 flex items-center justify-center text-xl group-hover:bg-indigo-500/10 transition-colors">
                        {agent.icon}
                    </div>
                    <div className="flex-1 min-w-0">
                        <div className="flex items-center justify-between mb-1">
                            <span className="text-xs font-bold text-white truncate">{agent.name}</span>
                            <span className="text-[8px] uppercase tracking-widest text-indigo-400 font-black animate-pulse">Active</span>
                        </div>
                        <div className="h-1 bg-white/5 rounded-full overflow-hidden">
                            <div
                                className="h-full bg-gradient-to-r from-indigo-500 to-cyan-400 rounded-full"
                                style={{
                                    width: '100%',
                                    animation: `progress-fill 2s cubic-bezier(0.16, 1, 0.3, 1) ${index * 0.4}s both`,
                                }}
                            />
                        </div>
                        <p className="text-[10px] text-[var(--muted)] mt-1 truncate">{agent.status}</p>
                    </div>
                </div>
            ))}
        </div>
    );
}
