"""Data models package."""
from app.models.candidate import CandidateProfile, Skill, Experience, Project
from app.models.job import JobRequirements
from app.models.output import (
    AnalysisRequest,
    AnalysisResponse,
    FitScores,
    CVFix,
    PortfolioFeedback,
    RoadmapWeek,
    InterviewPrep
)

__all__ = [
    "CandidateProfile",
    "Skill", 
    "Experience",
    "Project",
    "JobRequirements",
    "AnalysisRequest",
    "AnalysisResponse",
    "FitScores",
    "CVFix",
    "PortfolioFeedback",
    "RoadmapWeek",
    "InterviewPrep"
]
