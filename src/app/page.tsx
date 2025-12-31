"use client";

import { useState } from "react";
import CVUpload from "@/components/CVUpload";
import JobInput from "@/components/JobInput";
import LoadingState from "@/components/LoadingState";
import ScoreCard from "@/components/ScoreCard";
import FitSummaryCard from "@/components/FitSummaryCard";
import CVFixesCard from "@/components/CVFixesCard";
import RecruiterObjectionsCard from "@/components/RecruiterObjectionsCard";
import RoadmapCard from "@/components/RoadmapCard";
import InterviewPrepCard from "@/components/InterviewPrepCard";
import { AnalysisResponse } from "@/types/api";
import { analyzeCandidate, analyzeCandidatePDF } from "@/lib/api";

type ViewState = "input" | "loading" | "results";

export default function Home() {
  const [viewState, setViewState] = useState<ViewState>("input");
  const [cvText, setCvText] = useState("");
  const [cvFile, setCvFile] = useState<File | null>(null);
  const [jobTitle, setJobTitle] = useState("");
  const [jobDescription, setJobDescription] = useState("");
  const [results, setResults] = useState<AnalysisResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [activeTab, setActiveTab] = useState<string>("overview");

  const handleCVChange = (text: string, file?: File) => {
    setCvText(text);
    if (file) setCvFile(file);
  };

  const handleJobChange = (title: string, description: string) => {
    setJobTitle(title);
    setJobDescription(description);
  };

  const isValid = (cvText || cvFile) && jobTitle && jobDescription;

  const handleAnalyze = async () => {
    if (!isValid) return;

    setError(null);
    setViewState("loading");

    try {
      let response: AnalysisResponse;

      if (cvFile) {
        response = await analyzeCandidatePDF(cvFile, jobTitle, jobDescription);
      } else {
        response = await analyzeCandidate({
          cv_text: cvText,
          job_title: jobTitle,
          job_description: jobDescription,
        });
      }

      setResults(response);
      setViewState("results");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Analysis failed");
      setViewState("input");
    }
  };

  const handleReset = () => {
    setViewState("input");
    setResults(null);
    setCvText("");
    setCvFile(null);
    setJobTitle("");
    setJobDescription("");
    setActiveTab("overview");
  };

  return (
    <main className="min-h-screen">
      {/* Header */}
      <header className="border-b border-white/5 bg-[#0a0a0a]/60 backdrop-blur-xl sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-12 h-12 rounded-xl overflow-hidden border border-white/10 shadow-lg shadow-indigo-500/20">
              <img
                src="/logo.png"
                alt="AI Career Agent Logo"
                className="w-full h-full object-cover"
              />
            </div>
            <div>
              <h1 className="text-xl font-bold tracking-tight text-white">AI Career Agent</h1>
              <p className="text-[10px] uppercase tracking-widest text-[var(--muted)] font-semibold">Premium Analysis</p>
            </div>
          </div>

          {viewState === "results" && (
            <button
              onClick={handleReset}
              className="px-4 py-2 bg-white/5 hover:bg-white/10 border border-white/10 rounded-full text-sm font-medium transition-all flex items-center gap-2 group"
            >
              <span className="group-hover:-translate-x-1 transition-transform">←</span> New Analysis
            </button>
          )}
        </div>
      </header>

      <div className="max-w-7xl mx-auto px-6 py-12">
        {/* Input View */}
        {viewState === "input" && (
          <div className="animate-fade-in">
            {/* Hero */}
            <div className="text-center mb-16 relative">
              <div className="absolute -top-24 left-1/2 -translate-x-1/2 w-96 h-96 bg-indigo-500/10 rounded-full blur-[100px] pointer-events-none" />
              <h2 className="text-5xl md:text-6xl font-black mb-6 tracking-tight glow-headline">
                Get <span className="gradient-text">Honest</span> <br />Career Feedback
              </h2>
              <p className="text-[var(--muted)] text-lg max-w-2xl mx-auto leading-relaxed">
                Elite AI agents dissect your CV against any role. <br />
                <span className="text-white/80">No fluff. No generic advice. Just actionable intelligence.</span>
              </p>
            </div>

            {/* Input Grid */}
            <div className="grid lg:grid-cols-2 gap-8 mb-12">
              <CVUpload onCVChange={handleCVChange} />
              <JobInput onJobChange={handleJobChange} />
            </div>

            {/* Error */}
            {error && (
              <div className="mb-6 p-4 bg-red-500/10 border border-red-500/20 rounded-2xl text-red-400 text-sm flex items-center gap-3 animate-fade-in">
                <span>⚠️</span>
                <span>{error}</span>
              </div>
            )}

            {/* Analyze Button */}
            <div className="flex justify-center">
              <button
                onClick={handleAnalyze}
                disabled={!isValid}
                className={`group relative px-10 py-5 rounded-2xl text-xl font-bold transition-all flex items-center gap-4 overflow-hidden ${isValid
                  ? "bg-gradient-to-r from-indigo-600 to-cyan-500 text-white shadow-[0_0_30px_rgba(99,102,241,0.4)] hover:shadow-[0_0_40px_rgba(99,102,241,0.6)] hover:scale-[1.02] active:scale-[0.98]"
                  : "bg-white/5 text-white/20 cursor-not-allowed border border-white/5"
                  }`}
              >
                {isValid && (
                  <div className="absolute inset-0 bg-gradient-to-r from-white/0 via-white/20 to-white/0 -translate-x-full group-hover:translate-x-full transition-transform duration-1000" />
                )}
                <span>🚀</span>
                Analyze My Career Fit
              </button>
            </div>

            {/* Features */}
            <div className="mt-24 grid grid-cols-2 md:grid-cols-4 gap-8">
              {[
                { icon: "🎯", title: "Fit Scoring", desc: "4 multi-agent metrics" },
                { icon: "✨", title: "CV Optimization", desc: "STAR-format fixes" },
                { icon: "🕵️", title: "Recruiter Sim", desc: "30-second scan" },
                { icon: "🗺️", title: "Scale Roadmap", desc: "Weekly milestones" },
              ].map((feature) => (
                <div key={feature.title} className="group text-center">
                  <div className="text-4xl mb-4 group-hover:scale-110 transition-transform">{feature.icon}</div>
                  <div className="font-bold text-white mb-1">{feature.title}</div>
                  <div className="text-xs text-[var(--muted)]">{feature.desc}</div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Loading View */}
        {viewState === "loading" && <LoadingState />}

        {/* Results View */}
        {viewState === "results" && results && (
          <div className="max-w-6xl mx-auto animate-fade-in">
            {/* Tabs */}
            <div className="flex gap-2 sm:gap-4 mb-10 overflow-x-auto pb-4 no-scrollbar sticky top-0 z-50 bg-[#0a0a0a]/80 backdrop-blur-md -mx-4 px-4 py-2">
              {[
                { id: "overview", label: "Overview", icon: "📊" },
                { id: "cv", label: "CV Fixes", icon: "✨" },
                { id: "recruiter", label: "Recruiter View", icon: "🕵️" },
                { id: "roadmap", label: "Roadmap", icon: "🗺️" },
                { id: "interview", label: "Interview Prep", icon: "🎤" },
              ].map((tab) => (
                <button
                  key={tab.id}
                  onClick={() => setActiveTab(tab.id)}
                  className={`pill-tab whitespace-nowrap px-6 py-2.5 rounded-full text-sm font-bold transition-all flex items-center gap-2 border border-white/5 ${activeTab === tab.id
                    ? "bg-gradient-to-r from-indigo-500 to-cyan-400 text-white shadow-lg active"
                    : "bg-white/5 text-[var(--muted)] hover:text-white hover:bg-white/10"
                    }`}
                >
                  <span className="text-lg">{tab.icon}</span>
                  {tab.label}
                </button>
              ))}
            </div>

            <div className="min-h-[600px]">

              {/* Overview Tab */}
              {activeTab === "overview" && (
                <div className="space-y-6">
                  <div className="grid lg:grid-cols-3 gap-6">
                    <div className="lg:col-span-2">
                      <FitSummaryCard summary={results.fit_summary} />
                    </div>
                    <div className="space-y-4">
                      {/* Missing Skills */}
                      {results.missing_critical_skills.length > 0 && (
                        <div className="glass-card p-4">
                          <h4 className="font-semibold text-[var(--error)] mb-2 flex items-center gap-2">
                            <span>⚠️</span> Missing Critical Skills
                          </h4>
                          <div className="flex flex-wrap gap-2">
                            {results.missing_critical_skills.map((skill) => (
                              <span
                                key={skill}
                                className="px-2 py-1 bg-[var(--error)]/20 text-[var(--error)] rounded-lg text-sm"
                              >
                                {skill}
                              </span>
                            ))}
                          </div>
                        </div>
                      )}
                    </div>
                  </div>

                  {/* Score Cards */}
                  <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-4">
                    <ScoreCard
                      label="Skill Match"
                      score={results.scores.skill_match}
                      icon="🎯"
                      description="How well your skills match requirements"
                    />
                    <ScoreCard
                      label="Evidence Strength"
                      score={results.scores.evidence_strength}
                      icon="📋"
                      description="How well skills are demonstrated"
                    />
                    <ScoreCard
                      label="Portfolio Ready"
                      score={results.scores.portfolio_readiness}
                      icon="📁"
                      description="Quality of project portfolio"
                    />
                    <ScoreCard
                      label="Hiring Risk"
                      score={results.scores.hiring_risk}
                      icon="⚠️"
                      description="Risk factors for employer"
                      isRisk
                    />
                  </div>
                </div>
              )}

              {/* CV Tab */}
              {activeTab === "cv" && <CVFixesCard fixes={results.cv_fixes} />}

              {/* Recruiter Tab */}
              {activeTab === "recruiter" && (
                <RecruiterObjectionsCard objections={results.recruiter_objections} />
              )}

              {/* Roadmap Tab */}
              {activeTab === "roadmap" && <RoadmapCard weeks={results.roadmap} />}

              {/* Interview Tab */}
              {activeTab === "interview" && (
                <InterviewPrepCard prep={results.interview_prep} />
              )}
            </div>
          </div>
        )}
      </div>

      {/* Footer */}
      <footer className="border-t border-[var(--border)] mt-16 relative z-10">
        <div className="max-w-7xl mx-auto px-6 py-8 text-center text-[var(--muted)] text-sm">
          <p>AI Career Agent • Evidence-based guidance, no fluff • 2025 Premium Edition</p>
        </div>
      </footer>
    </main>
  );
}
