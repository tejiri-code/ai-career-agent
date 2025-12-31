"use client";

import { useState } from "react";
import { InterviewPrep } from "@/types/api";

interface InterviewPrepCardProps {
    prep: InterviewPrep;
}

export default function InterviewPrepCard({ prep }: InterviewPrepCardProps) {
    const [expandedIndex, setExpandedIndex] = useState<number | null>(null);

    const getCategoryIcon = (category: string) => {
        const lower = category.toLowerCase();
        if (lower.includes("technical")) return "💻";
        if (lower.includes("behavioral")) return "🧠";
        if (lower.includes("system") || lower.includes("design")) return "🏗️";
        if (lower.includes("cultural")) return "🤝";
        return "❓";
    };

    return (
        <div className="glass-card p-8 animate-fade-in border-white/10">
            <div className="mb-8">
                <h3 className="text-2xl font-black text-white flex items-center gap-3">
                    <span className="p-2 bg-indigo-500/10 rounded-lg">🎤</span>
                    Elite Interview Prep
                </h3>
                <p className="text-sm text-[var(--muted)] mt-1 font-medium tracking-tight">Customized strategy based on your unique profile</p>
            </div>

            <div className="grid lg:grid-cols-5 gap-8">
                {/* Left Column: Practice Areas & Tips */}
                <div className="lg:col-span-2 space-y-6">
                    {/* Weak Areas */}
                    {prep.weak_areas.length > 0 && (
                        <div className="p-6 bg-red-500/5 rounded-2xl border border-red-500/10 group hover:bg-red-500/10 transition-colors">
                            <div className="text-[10px] font-black text-red-400 mb-4 uppercase tracking-widest flex items-center gap-2">
                                <span>🎯</span> High-Priority Focus Areas
                            </div>
                            <ul className="space-y-3">
                                {prep.weak_areas.map((area, i) => (
                                    <li key={i} className="text-sm text-white/90 flex items-start gap-3">
                                        <span className="mt-1.5 w-1.5 h-1.5 rounded-full bg-red-500 shrink-0 shadow-[0_0_8px_rgba(239,68,68,0.5)]" />
                                        {area}
                                    </li>
                                ))}
                            </ul>
                        </div>
                    )}

                    {/* Preparation Tips */}
                    {prep.preparation_tips.length > 0 && (
                        <div className="p-6 bg-indigo-500/5 rounded-2xl border border-indigo-500/10">
                            <div className="text-[10px] font-black text-indigo-400 mb-4 uppercase tracking-widest flex items-center gap-2">
                                <span>💡</span> Expert Tips
                            </div>
                            <ul className="space-y-4">
                                {prep.preparation_tips.map((tip, i) => (
                                    <li key={i} className="text-sm text-white/80 flex items-start gap-3">
                                        <span className="text-indigo-400 font-bold shrink-0">{i + 1}.</span>
                                        {tip}
                                    </li>
                                ))}
                            </ul>
                        </div>
                    )}
                </div>

                {/* Right Column: AI-Generated Questions */}
                <div className="lg:col-span-3 space-y-4">
                    <div className="text-[10px] font-black text-[var(--muted)] mb-4 uppercase tracking-widest pl-1">Predicted Interview Questions</div>
                    <div className="space-y-3 max-h-[600px] overflow-y-auto pr-2 no-scrollbar">
                        {prep.questions.map((q, index) => {
                            const isExpanded = expandedIndex === index;
                            return (
                                <div
                                    key={index}
                                    className={`glass-card border-white/5 transition-all overflow-hidden ${isExpanded ? 'bg-white/5 ring-1 ring-indigo-500/20' : 'hover:bg-white/5'
                                        }`}
                                >
                                    <button
                                        onClick={() => setExpandedIndex(isExpanded ? null : index)}
                                        className="w-full p-5 text-left flex items-start gap-4"
                                    >
                                        <div className={`w-10 h-10 rounded-xl flex items-center justify-center text-xl shrink-0 transition-colors ${isExpanded ? 'bg-indigo-500 text-white' : 'bg-white/5 text-white/40'
                                            }`}>
                                            {getCategoryIcon(q.category)}
                                        </div>
                                        <div className="flex-1 pt-1">
                                            <div className="text-[8px] font-black text-indigo-400 uppercase tracking-[0.2em] mb-1">{q.category}</div>
                                            <div className="text-sm font-bold text-white group-hover:text-indigo-400 transition-colors leading-relaxed">
                                                {q.question}
                                            </div>
                                        </div>
                                        <span className={`text-[var(--muted)] transition-transform mt-2 ${isExpanded ? 'rotate-180' : ''}`}>
                                            ▼
                                        </span>
                                    </button>

                                    {isExpanded && (
                                        <div className="px-5 pb-6 animate-fade-in space-y-4">
                                            <div className="p-4 bg-emerald-500/5 rounded-2xl border border-emerald-500/10">
                                                <div className="text-[10px] text-emerald-400 font-black mb-2 uppercase tracking-widest flex items-center gap-2">
                                                    <span>💬</span> AI Recommended Answer
                                                </div>
                                                <p className="text-sm text-emerald-50/90 leading-relaxed whitespace-pre-line font-medium">{q.tailored_answer}</p>
                                            </div>

                                            {q.weak_areas_to_drill.length > 0 && (
                                                <div className="flex flex-wrap gap-2 pt-2">
                                                    {q.weak_areas_to_drill.map(skill => (
                                                        <span key={skill} className="px-2 py-0.5 rounded-md bg-white/5 border border-white/5 text-[9px] font-black text-indigo-300 uppercase tracking-widest">
                                                            Drill: {skill}
                                                        </span>
                                                    ))}
                                                </div>
                                            )}
                                        </div>
                                    )}
                                </div>
                            );
                        })}
                    </div>
                </div>
            </div>
        </div>
    );
}
