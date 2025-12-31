"use client";

import { FitSummary } from "@/types/api";

interface FitSummaryCardProps {
    summary: FitSummary;
}

export default function FitSummaryCard({ summary }: FitSummaryCardProps) {
    const getReadinessConfig = (readiness: string) => {
        switch (readiness) {
            case "STRONG_FIT":
                return {
                    color: "var(--success)",
                    bg: "rgba(16, 185, 129, 0.1)",
                    icon: "🎯",
                    label: "Strong Fit"
                };
            case "COMPETITIVE":
                return {
                    color: "var(--primary)",
                    bg: "rgba(99, 102, 241, 0.1)",
                    icon: "💪",
                    label: "Competitive"
                };
            case "NEEDS_WORK":
                return {
                    color: "var(--warning)",
                    bg: "rgba(245, 158, 11, 0.1)",
                    icon: "🔧",
                    label: "Needs Work"
                };
            default:
                return {
                    color: "var(--error)",
                    bg: "rgba(239, 68, 68, 0.1)",
                    icon: "⚠️",
                    label: "Not Ready"
                };
        }
    };

    const getProbabilityConfig = (prob: string) => {
        switch (prob) {
            case "HIGH":
                return { color: "var(--success)", icon: "🟢" };
            case "MEDIUM":
                return { color: "var(--warning)", icon: "🟡" };
            default:
                return { color: "var(--error)", icon: "🔴" };
        }
    };

    const readinessConfig = getReadinessConfig(summary.overall_readiness);
    const probConfig = getProbabilityConfig(summary.interview_probability);

    return (
        <div className="glass-card p-8 animate-fade-in border-white/10">
            <div className="flex flex-col sm:flex-row items-start sm:items-center gap-6 mb-8">
                <div
                    className="w-20 h-20 rounded-2xl flex items-center justify-center text-4xl shadow-lg"
                    style={{ backgroundColor: readinessConfig.bg }}
                >
                    {readinessConfig.icon}
                </div>
                <div>
                    <h2
                        className="text-3xl font-black tracking-tight"
                        style={{ color: readinessConfig.color }}
                    >
                        {readinessConfig.label}
                    </h2>
                    <p className="text-[var(--muted)] font-medium uppercase tracking-widest text-xs mt-1">Strategic Readiness Score</p>
                </div>
            </div>

            <div className="grid gap-6">
                {/* Interview Probability */}
                <div className="flex items-center justify-between p-5 bg-black/40 border border-white/5 rounded-2xl">
                    <span className="text-sm font-bold text-white uppercase tracking-wider">Interview Probability</span>
                    <span className="flex items-center gap-2 font-black text-lg" style={{ color: probConfig.color }}>
                        <span className="animate-pulse">{probConfig.icon}</span> {summary.interview_probability}
                    </span>
                </div>

                <div className="grid md:grid-cols-2 gap-4">
                    {/* Biggest Risk */}
                    <div className="p-5 bg-red-500/5 border border-red-500/10 rounded-2xl group hover:bg-red-500/10 transition-colors">
                        <div className="flex items-center gap-2 text-red-400 font-black text-xs uppercase tracking-widest mb-3">
                            <span>⚠️</span> Primary Hiring Risk
                        </div>
                        <p className="text-sm text-white/90 leading-relaxed font-medium">{summary.biggest_hiring_risk}</p>
                    </div>

                    {/* Fastest Improvement */}
                    <div className="p-5 bg-emerald-500/5 border border-emerald-500/10 rounded-2xl group hover:bg-emerald-500/10 transition-colors">
                        <div className="flex items-center gap-2 text-emerald-400 font-black text-xs uppercase tracking-widest mb-3">
                            <span>🚀</span> High-Impact Lever
                        </div>
                        <p className="text-sm text-white/90 leading-relaxed font-medium">{summary.fastest_improvement_lever}</p>
                    </div>
                </div>
            </div>
        </div>
    );
}
