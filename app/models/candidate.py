"""Candidate profile data models."""
from typing import List, Optional, Literal
from pydantic import BaseModel, Field


class Skill(BaseModel):
    """A skill with evidence of proficiency."""
    name: str = Field(..., description="Skill name")
    evidence: Optional[str] = Field(default="", description="Evidence of skill usage")
    level: Optional[str] = Field(default=None, description="Proficiency level")
    verification_status: Literal["VERIFIED", "WEAK_EVIDENCE", "UNVERIFIED"] = Field(
        default="UNVERIFIED",
        description="Evidence verification status"
    )


class Experience(BaseModel):
    """Work experience entry."""
    role: str = Field(..., description="Job title")
    company: Optional[str] = Field(default="", description="Company name")
    duration: Optional[str] = Field(default="", description="Employment duration")
    impact: Optional[str] = Field(default="", description="Key impact/responsibilities")
    metrics: Optional[str] = Field(default="", description="Quantifiable achievements")


class Project(BaseModel):
    """Portfolio project."""
    name: str = Field(..., description="Project name")
    description: Optional[str] = Field(default="", description="Project description")
    tech: List[str] = Field(default_factory=list, description="Technologies used")
    outcomes: Optional[str] = Field(default="", description="Project outcomes/results")
    url: Optional[str] = Field(default=None, description="Project URL")
    is_deployable: bool = Field(default=False, description="Whether project is live/deployable")


class Education(BaseModel):
    """Education entry."""
    degree: str = Field(..., description="Degree/qualification")
    institution: Optional[str] = Field(default="", description="Institution name")
    year: Optional[str] = Field(default="", description="Graduation year")
    grade: Optional[str] = Field(default=None, description="Grade/classification")


class Certification(BaseModel):
    """Professional certification."""
    name: str = Field(..., description="Certification name")
    issuer: Optional[str] = Field(default="", description="Issuing organization")
    date: Optional[str] = Field(default="", description="Issue date")
    expiry: Optional[str] = Field(default=None, description="Expiry date if applicable")


class CandidateProfile(BaseModel):
    """Normalized candidate profile from CV and other sources."""
    status: Literal["COMPLETE", "INCOMPLETE"] = Field(
        default="INCOMPLETE",
        description="Profile completeness status"
    )
    skills: List[Skill] = Field(default_factory=list, description="Technical and soft skills")
    experience: List[Experience] = Field(default_factory=list, description="Work history")
    projects: List[Project] = Field(default_factory=list, description="Portfolio projects")
    education: List[Education] = Field(default_factory=list, description="Education history")
    certifications: List[Certification] = Field(default_factory=list, description="Certifications")
    summary: Optional[str] = Field(default="", description="Professional summary")
    linkedin_url: Optional[str] = Field(default=None, description="LinkedIn profile URL")
    github_url: Optional[str] = Field(default=None, description="GitHub profile URL")
