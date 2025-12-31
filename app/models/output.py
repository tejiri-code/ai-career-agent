"""Output data models for API responses."""
from typing import List, Dict, Optional, Literal
from pydantic import BaseModel, Field


class FitScores(BaseModel):
    """Quantified readiness scores."""
    skill_match: int = Field(..., ge=0, le=100, description="Skill match score 0-100")
    evidence_strength: int = Field(..., ge=0, le=100, description="Evidence strength 0-100")
    portfolio_readiness: int = Field(..., ge=0, le=100, description="Portfolio readiness 0-100")
    hiring_risk: int = Field(..., ge=0, le=100, description="Hiring risk score 0-100 (lower is better)")


class CVFix(BaseModel):
    """CV improvement recommendation."""
    original: str = Field(..., description="Original bullet point")
    improved: str = Field(..., description="Improved version (STAR format)")
    issue: str = Field(..., description="Issue identified")
    category: Literal["vague_metrics", "missing_dates", "buzzword_inflation", "weak_impact", "formatting"] = Field(
        ..., description="Type of issue"
    )


class PortfolioFeedback(BaseModel):
    """Feedback on a portfolio project."""
    project_name: str = Field(..., description="Project name")
    demonstrates_skill: bool = Field(..., description="Does it demonstrate target skill?")
    is_deployable: bool = Field(..., description="Is it deployable/live?")
    has_metrics: bool = Field(..., description="Are metrics present?")
    skills_verified: List[str] = Field(default_factory=list, description="Skills verified by this project")
    improvement_suggestions: List[str] = Field(default_factory=list, description="Improvement suggestions")


class RecruiterObjection(BaseModel):
    """Predicted recruiter objection."""
    objection: str = Field(..., description="The objection")
    severity: int = Field(..., ge=1, le=10, description="Severity 1-10")
    rebuttal: str = Field(..., description="Suggested rebuttal")


class RoadmapWeek(BaseModel):
    """Weekly objective in the improvement roadmap."""
    week: int = Field(..., ge=1, le=6, description="Week number")
    objective: str = Field(..., description="Weekly objective")
    deliverables: List[str] = Field(..., description="Concrete deliverables")
    success_criteria: str = Field(..., description="How to measure success")
    hours_required: int = Field(default=10, description="Estimated hours needed")


class InterviewQuestion(BaseModel):
    """Interview question with tailored answer."""
    question: str = Field(..., description="The interview question")
    category: str = Field(..., description="Question category")
    tailored_answer: str = Field(..., description="Answer using candidate's experience")
    weak_areas_to_drill: List[str] = Field(default_factory=list, description="Areas to practice")


class InterviewPrep(BaseModel):
    """Interview preparation package."""
    questions: List[InterviewQuestion] = Field(..., description="Likely questions with answers")
    weak_areas: List[str] = Field(default_factory=list, description="Overall weak areas")
    preparation_tips: List[str] = Field(default_factory=list, description="Preparation tips")


class FitSummary(BaseModel):
    """Summary of candidate fit."""
    overall_readiness: Literal["NOT_READY", "NEEDS_WORK", "COMPETITIVE", "STRONG_FIT"] = Field(
        ..., description="Overall readiness verdict"
    )
    biggest_hiring_risk: str = Field(..., description="Primary concern for recruiters")
    fastest_improvement_lever: str = Field(..., description="Quickest way to improve chances")
    interview_probability: Literal["LOW", "MEDIUM", "HIGH"] = Field(
        ..., description="Estimated chance of getting interview"
    )
    summary_text: str = Field(..., description="Human-readable summary")


class AnalysisRequest(BaseModel):
    """API request for career analysis."""
    cv_text: Optional[str] = Field(default=None, description="CV content as text")
    job_title: str = Field(..., description="Target job title")
    job_description: str = Field(..., description="Full job description text")
    linkedin_summary: Optional[str] = Field(default=None, description="LinkedIn summary text")
    github_urls: Optional[List[str]] = Field(default=None, description="GitHub repository URLs")


class AnalysisResponse(BaseModel):
    """Full analysis response."""
    fit_summary: FitSummary = Field(..., description="Overall fit summary")
    scores: FitScores = Field(..., description="Quantified scores")
    cv_fixes: List[CVFix] = Field(default_factory=list, description="CV improvements")
    portfolio_feedback: List[PortfolioFeedback] = Field(default_factory=list, description="Portfolio feedback")
    recruiter_objections: List[RecruiterObjection] = Field(default_factory=list, description="Predicted objections")
    roadmap: List[RoadmapWeek] = Field(default_factory=list, description="Improvement roadmap")
    interview_prep: InterviewPrep = Field(..., description="Interview preparation")
    missing_critical_skills: List[str] = Field(default_factory=list, description="Critical missing skills")
