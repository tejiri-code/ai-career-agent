"use client";

import { useState, ChangeEvent } from "react";

interface JobInputProps {
    onJobChange: (title: string, description: string) => void;
}

export default function JobInput({ onJobChange }: JobInputProps) {
    const [jobTitle, setJobTitle] = useState("");
    const [jobDescription, setJobDescription] = useState("");

    const handleTitleChange = (e: ChangeEvent<HTMLInputElement>) => {
        const title = e.target.value;
        setJobTitle(title);
        onJobChange(title, jobDescription);
    };

    const handleDescriptionChange = (e: ChangeEvent<HTMLTextAreaElement>) => {
        const desc = e.target.value;
        setJobDescription(desc);
        onJobChange(jobTitle, desc);
    };

    return (
        <div className="glass-card p-8 animate-fade-in group hover:shadow-cyan-500/10" style={{ animationDelay: "0.1s" }}>
            <div className="mb-6">
                <h2 className="text-2xl font-bold text-white flex items-center gap-3">
                    <span className="p-2 bg-cyan-500/10 rounded-lg">🎯</span>
                    Target Role
                </h2>
                <p className="text-sm text-[var(--muted)] mt-1">Help the agents understand the goal</p>
            </div>

            <div className="space-y-6">
                <div>
                    <label className="block text-[10px] items-center gap-2 uppercase tracking-widest font-black text-cyan-400 mb-2">
                        Desired Job Title
                    </label>
                    <input
                        type="text"
                        value={jobTitle}
                        onChange={handleTitleChange}
                        placeholder="e.g., Lead AI Engineer"
                        className="w-full bg-black/40 border border-white/5 rounded-2xl px-6 py-4 text-sm font-medium focus:outline-none focus:ring-2 focus:ring-cyan-500/50 focus:border-cyan-500/50 transition-all placeholder:text-[var(--muted)]/50"
                    />
                </div>

                <div>
                    <label className="block text-[10px] items-center gap-2 uppercase tracking-widest font-black text-cyan-400 mb-2">
                        Full Job Description
                    </label>
                    <textarea
                        value={jobDescription}
                        onChange={handleDescriptionChange}
                        placeholder="Paste the requirements here...
    
Be sure to include:
• Core Responsibilities
• Hard Skill Requirements
• Company Culture"
                        className="w-full h-48 bg-black/40 border border-white/5 rounded-2xl p-6 text-sm resize-none focus:outline-none focus:ring-2 focus:ring-cyan-500/50 focus:border-cyan-500/50 transition-all placeholder:text-[var(--muted)]/50 leading-relaxed font-mono"
                    />
                </div>
            </div>
        </div>
    );
}
