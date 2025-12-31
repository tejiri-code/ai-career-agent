"use client";

import { CVFix } from "@/types/api";

interface CVFixesCardProps {
    fixes: CVFix[];
}

export default function CVFixesCard({ fixes }: CVFixesCardProps) {
    const getCategoryConfig = (category: string) => {
        switch (category) {
            case "vague_metrics":
                return { icon: "📊", label: "Vague Metrics", color: "var(--warning)" };
            case "missing_dates":
                return { icon: "📅", label: "Missing Dates", color: "var(--error)" };
            case "buzzword_inflation":
                return { icon: "💨", label: "Buzzword Inflation", color: "var(--warning)" };
            case "weak_impact":
                return { icon: "📉", label: "Weak Impact", color: "var(--error)" };
            default:
                return { icon: "📝", label: "Formatting", color: "var(--muted)" };
        }
    };

    if (fixes.length === 0) {
        return (
            <div className="glass-card p-6 animate-fade-in">
                <h3 className="text-xl font-semibold flex items-center gap-2 mb-4">
                    <span>✏️</span> CV Improvements
                </h3>
                <p className="text-[var(--success)] flex items-center gap-2">
                    <span>✅</span> No major issues found!
                </p>
            </div>
        );
    }

    return (
        <div className="glass-card p-8 animate-fade-in border-white/10">
            <div className="flex items-center justify-between mb-8">
                <div>
                    <h3 className="text-2xl font-black text-white flex items-center gap-3">
                        <span className="p-2 bg-indigo-500/10 rounded-lg">✨</span>
                        CV Optimization
                    </h3>
                    <p className="text-sm text-[var(--muted)] mt-1 font-medium tracking-tight">Applying STAR-format precision to your bullet points</p>
                </div>
                <div className="px-3 py-1 bg-red-500/10 text-red-400 rounded-lg text-xs font-black uppercase tracking-widest border border-red-500/20">
                    {fixes.length} Critical Fixes
                </div>
            </div>

            <div className="space-y-6 max-h-[600px] overflow-y-auto pr-4 no-scrollbar">
                {fixes.map((fix, index) => {
                    const config = getCategoryConfig(fix.category);
                    return (
                        <div
                            key={index}
                            className="glass-card p-6 border-white/5 hover:border-indigo-500/20 transition-all group"
                            style={{ animationDelay: `${index * 0.1}s` }}
                        >
                            <div className="flex items-center gap-2 mb-4">
                                <span className="p-1.5 bg-white/5 rounded-lg group-hover:bg-indigo-500/10 transition-colors">{config.icon}</span>
                                <span className="text-[10px] font-black uppercase tracking-widest" style={{ color: config.color }}>
                                    {config.label}
                                </span>
                            </div>

                            <div className="grid md:grid-cols-2 gap-4 mb-4">
                                {/* Original */}
                                <div className="space-y-2">
                                    <div className="text-[10px] text-[var(--muted)] font-black uppercase tracking-widest pl-1">Low Impact</div>
                                    <div className="text-sm text-white/40 line-through bg-red-500/5 p-4 rounded-2xl border border-red-500/10 italic">
                                        &quot;{fix.original}&quot;
                                    </div>
                                </div>

                                {/* Improved */}
                                <div className="space-y-2">
                                    <div className="text-[10px] text-emerald-400 font-black uppercase tracking-widest pl-1">High Impact (STAR)</div>
                                    <div className="text-sm text-emerald-50 text-white shadow-sm bg-emerald-500/5 p-4 rounded-2xl border border-emerald-500/20 font-medium">
                                        &quot;{fix.improved}&quot;
                                    </div>
                                </div>
                            </div>

                            {/* Issue explanation */}
                            <div className="p-3 bg-white/5 rounded-xl border border-white/5">
                                <p className="text-xs text-[var(--muted)] flex items-center gap-2">
                                    <span className="text-indigo-400 font-bold">INSIGHT:</span> {fix.issue}
                                </p>
                            </div>
                        </div>
                    );
                })}
            </div>
        </div>
    );
}
