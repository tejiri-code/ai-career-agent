// API Response Types

export interface Skill {
    name: string;
    evidence: string;
    level?: string;
    verification_status: "VERIFIED" | "WEAK_EVIDENCE" | "UNVERIFIED";
}

export interface Experience {
    role: string;
    company: string;
    duration: string;
    impact: string;
    metrics: string;
}

export interface Project {
    name: string;
    description: string;
    tech: string[];
    outcomes: string;
    url?: string;
    is_deployable: boolean;
}

export interface FitScores {
    skill_match: number;
    evidence_strength: number;
    portfolio_readiness: number;
    hiring_risk: number;
}

export interface CVFix {
    original: string;
    improved: string;
    issue: string;
    category: "vague_metrics" | "missing_dates" | "buzzword_inflation" | "weak_impact" | "formatting";
}

export interface PortfolioFeedback {
    project_name: string;
    demonstrates_skill: boolean;
    is_deployable: boolean;
    has_metrics: boolean;
    skills_verified: string[];
    improvement_suggestions: string[];
}

export interface RecruiterObjection {
    objection: string;
    severity: number;
    rebuttal: string;
}

export interface RoadmapWeek {
    week: number;
    objective: string;
    deliverables: string[];
    success_criteria: string;
    hours_required: number;
}

export interface InterviewQuestion {
    question: string;
    category: string;
    tailored_answer: string;
    weak_areas_to_drill: string[];
}

export interface InterviewPrep {
    questions: InterviewQuestion[];
    weak_areas: string[];
    preparation_tips: string[];
}

export interface FitSummary {
    overall_readiness: "NOT_READY" | "NEEDS_WORK" | "COMPETITIVE" | "STRONG_FIT";
    biggest_hiring_risk: string;
    fastest_improvement_lever: string;
    interview_probability: "LOW" | "MEDIUM" | "HIGH";
    summary_text: string;
}

export interface AnalysisResponse {
    fit_summary: FitSummary;
    scores: FitScores;
    cv_fixes: CVFix[];
    portfolio_feedback: PortfolioFeedback[];
    recruiter_objections: RecruiterObjection[];
    roadmap: RoadmapWeek[];
    interview_prep: InterviewPrep;
    missing_critical_skills: string[];
}

export interface AnalysisRequest {
    cv_text?: string;
    job_title: string;
    job_description: string;
    linkedin_summary?: string;
    github_urls?: string[];
}
