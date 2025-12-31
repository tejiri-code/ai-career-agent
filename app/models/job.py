"""Job requirements data models."""
from typing import List, Dict
from pydantic import BaseModel, Field


class JobRequirements(BaseModel):
    """Parsed job requirements from job description."""
    title: str = Field(..., description="Job title")
    core_skills: List[str] = Field(default_factory=list, description="Must-have skills")
    secondary_skills: List[str] = Field(default_factory=list, description="Nice-to-have skills")
    soft_skills: List[str] = Field(default_factory=list, description="Required soft skills")
    experience_years: str = Field(default="", description="Required years of experience")
    priority_weights: Dict[str, float] = Field(
        default_factory=dict,
        description="Importance weight for each skill (0-1)"
    )
    key_responsibilities: List[str] = Field(
        default_factory=list,
        description="Main job responsibilities"
    )
    company_context: str = Field(default="", description="Company/team context")
