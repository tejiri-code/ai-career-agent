"use client";

import { RoadmapWeek } from "@/types/api";

interface RoadmapCardProps {
    weeks: RoadmapWeek[];
}

export default function RoadmapCard({ weeks }: RoadmapCardProps) {
    if (weeks.length === 0) {
        return (
            <div className="glass-card p-6 animate-fade-in">
                <h3 className="text-xl font-semibold flex items-center gap-2 mb-4">
                    <span>🗺️</span> Improvement Roadmap
                </h3>
                <p className="text-[var(--muted)]">No roadmap needed - you&apos;re ready!</p>
            </div>
        );
    }

    const totalHours = weeks.reduce((sum, w) => sum + w.hours_required, 0);

    return (
        <div className="glass-card p-8 animate-fade-in border-white/10">
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-10">
                <div>
                    <h3 className="text-2xl font-black text-white flex items-center gap-3">
                        <span className="p-2 bg-indigo-500/10 rounded-lg">🗺️</span>
                        Execution Roadmap
                    </h3>
                    <p className="text-sm text-[var(--muted)] mt-1 font-medium italic">High-velocity skills acquisition plan</p>
                </div>
                <div className="flex items-center gap-3 px-4 py-2 bg-white/5 rounded-2xl border border-white/5">
                    <div className="text-center">
                        <div className="text-xs font-black text-indigo-400 uppercase tracking-tighter">Duration</div>
                        <div className="text-lg font-black text-white">{weeks.length}w</div>
                    </div>
                    <div className="w-px h-8 bg-white/10" />
                    <div className="text-center">
                        <div className="text-xs font-black text-cyan-400 uppercase tracking-tighter">Investment</div>
                        <div className="text-lg font-black text-white">{totalHours}h</div>
                    </div>
                </div>
            </div>

            <div className="relative">
                {/* Timeline line */}
                <div className="absolute left-8 top-10 bottom-10 w-px bg-gradient-to-b from-indigo-500 via-cyan-400 to-transparent opacity-20" />

                <div className="space-y-10">
                    {weeks.map((week, index) => (
                        <div
                            key={week.week}
                            className="relative pl-20 animate-fade-in group"
                            style={{ animationDelay: `${index * 0.15}s` }}
                        >
                            {/* Week marker */}
                            <div className="absolute left-4 w-8 h-8 rounded-xl bg-indigo-500 flex items-center justify-center text-xs font-black text-white shadow-lg shadow-indigo-500/20 group-hover:scale-110 transition-transform z-10">
                                W{week.week}
                            </div>

                            <div className="glass-card p-6 border-white/5 hover:border-indigo-500/20 group-hover:bg-white/5 transition-all">
                                <div className="flex items-center justify-between mb-4">
                                    <h4 className="text-lg font-black text-white tracking-tight">Phase {week.week}: {week.objective}</h4>
                                    <span className="px-2 py-1 bg-white/5 rounded text-[10px] font-black text-indigo-400 uppercase tracking-widest border border-white/5">
                                        ⏱️ {week.hours_required}H Focus
                                    </span>
                                </div>

                                <div className="grid md:grid-cols-2 gap-6 mb-6">
                                    <div>
                                        <div className="text-[10px] font-black text-[var(--muted)] mb-3 uppercase tracking-widest">Key Deliverables</div>
                                        <ul className="space-y-2">
                                            {week.deliverables.map((d, i) => (
                                                <li key={i} className="text-sm flex items-start gap-3 text-white/80">
                                                    <span className="mt-1 w-1.5 h-1.5 rounded-full bg-emerald-400 shrink-0" />
                                                    {d}
                                                </li>
                                            ))}
                                        </ul>
                                    </div>
                                    <div className="flex flex-col justify-end">
                                        <div className="p-4 bg-indigo-500/5 rounded-2xl border border-indigo-500/10">
                                            <div className="text-[10px] font-black text-indigo-400 mb-2 uppercase tracking-widest flex items-center gap-2">
                                                <span>🎯</span> Success Metric
                                            </div>
                                            <p className="text-xs text-white/70 font-medium leading-relaxed">{week.success_criteria}</p>
                                        </div>
                                    </div>
                                </div>
                            </div>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    );
}
