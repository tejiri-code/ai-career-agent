"use client";

import { RecruiterObjection } from "@/types/api";

interface RecruiterObjectionsCardProps {
    objections: RecruiterObjection[];
}

export default function RecruiterObjectionsCard({ objections }: RecruiterObjectionsCardProps) {
    const getSeverityConfig = (severity: number) => {
        if (severity >= 7) return { color: "var(--error)", label: "Critical" };
        if (severity >= 4) return { color: "var(--warning)", label: "Moderate" };
        return { color: "var(--muted)", label: "Minor" };
    };

    if (objections.length === 0) {
        return (
            <div className="glass-card p-6 animate-fade-in">
                <h3 className="text-xl font-semibold flex items-center gap-2 mb-4">
                    <span>👤</span> Recruiter Objections
                </h3>
                <p className="text-[var(--success)] flex items-center gap-2">
                    <span>✅</span> No major objections predicted!
                </p>
            </div>
        );
    }

    return (
        <div className="glass-card p-8 animate-fade-in border-white/10">
            <div className="mb-8">
                <h3 className="text-2xl font-black text-white flex items-center gap-3">
                    <span className="p-2 bg-indigo-500/10 rounded-lg">🕵️</span>
                    Recruiter Perspective
                </h3>
                <p className="text-sm text-[var(--muted)] mt-1 font-medium tracking-wide">
                    Simulated 30-second rapid-fire resume scan
                </p>
            </div>

            <div className="grid gap-6">
                {objections.map((obj, index) => {
                    const config = getSeverityConfig(obj.severity);
                    const isSevere = obj.severity >= 7;
                    return (
                        <div
                            key={index}
                            className={`glass-card p-6 border-l-4 transition-all hover:translate-x-1 ${isSevere ? 'border-l-red-500 bg-red-500/5' : 'border-l-amber-500 bg-amber-500/5'
                                }`}
                            style={{ animationDelay: `${index * 0.1}s` }}
                        >
                            <div className="flex items-center justify-between mb-4">
                                <span className={`text-[10px] font-black uppercase tracking-widest px-2 py-1 rounded bg-white/5 ${isSevere ? 'text-red-400' : 'text-amber-400'
                                    }`}>
                                    Flag #{index + 1}
                                </span>
                                <div className="flex items-center gap-2">
                                    <div className="text-xs font-bold text-white/60">SEVERITY</div>
                                    <div className="flex gap-1">
                                        {[...Array(10)].map((_, i) => (
                                            <div
                                                key={i}
                                                className={`w-1.5 h-3 rounded-full ${i < obj.severity
                                                        ? (isSevere ? 'bg-red-500' : 'bg-amber-500')
                                                        : 'bg-white/5'
                                                    }`}
                                            />
                                        ))}
                                    </div>
                                </div>
                            </div>

                            {/* Objection */}
                            <div className="mb-6">
                                <h4 className="text-sm font-bold text-white mb-2 flex items-center gap-2">
                                    <span>⚠️</span> Predicted Hesitation
                                </h4>
                                <p className="text-sm text-white/80 leading-relaxed italic">&quot;{obj.objection}&quot;</p>
                            </div>

                            {/* Rebuttal */}
                            <div className="p-4 bg-emerald-500/5 rounded-xl border border-emerald-500/10">
                                <div className="text-[10px] text-emerald-400 font-black mb-2 uppercase tracking-widest flex items-center gap-2">
                                    <span>💬</span> Strategic Rebuttal
                                </div>
                                <p className="text-sm text-emerald-100/80 leading-relaxed">{obj.rebuttal}</p>
                            </div>
                        </div>
                    );
                })}
            </div>
        </div>
    );
}
