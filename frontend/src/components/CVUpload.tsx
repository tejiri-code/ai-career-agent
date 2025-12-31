"use client";

import { useState, useRef, DragEvent, ChangeEvent } from "react";

interface CVUploadProps {
    onCVChange: (text: string, file?: File) => void;
}

export default function CVUpload({ onCVChange }: CVUploadProps) {
    const [mode, setMode] = useState<"text" | "pdf">("text");
    const [cvText, setCvText] = useState("");
    const [fileName, setFileName] = useState<string | null>(null);
    const [isDragging, setIsDragging] = useState(false);
    const fileInputRef = useRef<HTMLInputElement>(null);

    const handleTextChange = (e: ChangeEvent<HTMLTextAreaElement>) => {
        const text = e.target.value;
        setCvText(text);
        onCVChange(text);
    };

    const handleFileSelect = (file: File) => {
        if (file.type === "application/pdf") {
            setFileName(file.name);
            onCVChange("", file);
        } else {
            alert("Please upload a PDF file");
        }
    };

    const handleDrop = (e: DragEvent<HTMLDivElement>) => {
        e.preventDefault();
        setIsDragging(false);
        const file = e.dataTransfer.files[0];
        if (file) handleFileSelect(file);
    };

    const handleDragOver = (e: DragEvent<HTMLDivElement>) => {
        e.preventDefault();
        setIsDragging(true);
    };

    const handleDragLeave = () => setIsDragging(false);

    const handleClick = () => fileInputRef.current?.click();

    const handleInputChange = (e: ChangeEvent<HTMLInputElement>) => {
        const file = e.target.files?.[0];
        if (file) handleFileSelect(file);
    };

    return (
        <div className="glass-card p-8 animate-fade-in group hover:shadow-indigo-500/10">
            <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6">
                <div>
                    <h2 className="text-2xl font-bold text-white flex items-center gap-3">
                        <span className="p-2 bg-indigo-500/10 rounded-lg">📄</span>
                        Professional CV
                    </h2>
                    <p className="text-sm text-[var(--muted)] mt-1">Upload PDF or paste RAW text</p>
                </div>
                <div className="flex bg-white/5 p-1 rounded-xl border border-white/5">
                    <button
                        onClick={() => setMode("text")}
                        className={`flex-1 md:flex-none px-4 py-2 rounded-lg text-xs font-bold transition-all uppercase tracking-wider ${mode === "text"
                            ? "bg-indigo-500 text-white shadow-lg"
                            : "text-[var(--muted)] hover:text-white"
                            }`}
                    >
                        Text Mode
                    </button>
                    <button
                        onClick={() => setMode("pdf")}
                        className={`flex-1 md:flex-none px-4 py-2 rounded-lg text-xs font-bold transition-all uppercase tracking-wider ${mode === "pdf"
                            ? "bg-indigo-500 text-white shadow-lg"
                            : "text-[var(--muted)] hover:text-white"
                            }`}
                    >
                        PDF Mode
                    </button>
                </div>
            </div>

            {mode === "text" ? (
                <div className="relative group">
                    <textarea
                        value={cvText}
                        onChange={handleTextChange}
                        placeholder="Paste your CV content here...
    
Focus on:
• Impact (Numbers & Outcomes)
• Tech Stack & Expert Skills
• Project Architecture"
                        className="w-full h-64 bg-black/40 border border-white/5 rounded-2xl p-6 text-sm resize-none focus:outline-none focus:ring-2 focus:ring-indigo-500/50 focus:border-indigo-500/50 transition-all placeholder:text-[var(--muted)]/50 leading-relaxed font-mono"
                    />
                    <div className="absolute top-4 right-4 text-[var(--muted)]/20 pointer-events-none group-focus-within:opacity-0 transition-opacity">
                        <div className="flex flex-col items-end gap-1">
                            <div className="w-12 h-1 bg-current rounded-full" />
                            <div className="w-8 h-1 bg-current rounded-full" />
                        </div>
                    </div>
                </div>
            ) : (
                <div
                    onClick={handleClick}
                    onDrop={handleDrop}
                    onDragOver={handleDragOver}
                    onDragLeave={handleDragLeave}
                    className={`h-64 border-2 border-dashed rounded-2xl flex flex-col items-center justify-center cursor-pointer transition-all relative overflow-hidden group ${isDragging
                        ? "border-indigo-500 bg-indigo-500/10"
                        : fileName
                            ? "border-emerald-500/50 bg-emerald-500/5"
                            : "border-white/10 hover:border-indigo-500/50 hover:bg-white/5"
                        }`}
                >
                    <input
                        ref={fileInputRef}
                        type="file"
                        accept=".pdf"
                        onChange={handleInputChange}
                        className="hidden"
                    />
                    <div className="relative z-10 flex flex-col items-center">
                        {fileName ? (
                            <>
                                <div className="w-16 h-16 bg-emerald-500/20 rounded-full flex items-center justify-center mb-4 text-3xl animate-fade-in">
                                    ✅
                                </div>
                                <p className="text-emerald-400 font-bold">{fileName}</p>
                                <p className="text-xs text-[var(--muted)] mt-2 uppercase tracking-tighter">Click to replace document</p>
                            </>
                        ) : (
                            <>
                                <div className="w-16 h-16 bg-white/5 rounded-full flex items-center justify-center mb-4 text-3xl group-hover:scale-110 group-hover:bg-indigo-500/20 transition-all">
                                    📤
                                </div>
                                <p className="text-white/80 font-medium whitespace-nowrap">
                                    Drop PDF or <span className="text-indigo-400 font-bold underline underline-offset-4">Browse</span>
                                </p>
                                <p className="text-[10px] text-[var(--muted)] mt-2 uppercase tracking-widest font-bold">Standard PDF only</p>
                            </>
                        )}
                    </div>
                    {isDragging && (
                        <div className="absolute inset-0 bg-indigo-600/10 backdrop-blur-[2px] animate-pulse" />
                    )}
                </div>
            )}
        </div>
    );
}
