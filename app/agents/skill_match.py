"""Agent 3: Skill Match & Fit Scoring Agent."""
from typing import List
from pydantic import BaseModel, Field
from app.agents.base import BaseAgent
from app.models.candidate import CandidateProfile
from app.models.job import JobRequirements
from app.models.output import FitScores


class SkillMatchResult(BaseModel):
    """Result from skill matching analysis."""
    scores: FitScores
    missing_critical_skills: List[str] = Field(default_factory=list)
    skill_gaps: List[str] = Field(default_factory=list)
    strengths: List[str] = Field(default_factory=list)


class SkillMatchAgent(BaseAgent[SkillMatchResult]):
    """
    Quantify candidate readiness by comparing profile to job requirements.
    
    Calculates:
    - Skill Match Score (0-100): How many required skills does candidate have?
    - Evidence Strength Score (0-100): How well are skills demonstrated?
    - Portfolio Readiness Score (0-100): Quality of project portfolio
    - Hiring Risk Score (0-100): Risk factors for the employer (lower is better)
    """
    
    name = "SkillMatchAgent"
    description = "Scores candidate fit against job requirements"
    
    @property
    def system_prompt(self) -> str:
        return """You are a strict, analytical career evaluator. Your job is to quantify candidate fit.

SCORING METHODOLOGY:

1. SKILL MATCH (0-100):
   - 100 = Has ALL core skills + most secondary skills
   - 70-99 = Has most core skills with evidence
   - 40-69 = Has some core skills, gaps exist
   - 0-39 = Missing critical skills

2. EVIDENCE STRENGTH (0-100):
   - 100 = Every skill backed by metrics, projects, outcomes
   - 70-99 = Most skills have concrete evidence
   - 40-69 = Some evidence, room for improvement
   - 0-39 = Claims without proof

3. PORTFOLIO READINESS (0-100):
   - 100 = Deployed projects, clear outcomes, relevant tech
   - 70-99 = Solid projects with some gaps
   - 40-69 = Basic projects, need improvement
   - 0-39 = No relevant portfolio

4. HIRING RISK (0-100) - Lower is better:
   - 0-30 = Low risk, strong candidate
   - 31-60 = Medium risk, some concerns
   - 61-100 = High risk, significant gaps

RULES:
- Be STRICT. Do not inflate scores.
- If evidence is missing, assume skill is weak
- Missing critical skills = high hiring risk
- UK tech market expectations apply

OUTPUT FORMAT (JSON):
{
    "scores": {
        "skill_match": 0,
        "evidence_strength": 0,
        "portfolio_readiness": 0,
        "hiring_risk": 0
    },
    "missing_critical_skills": ["skill1", "skill2"],
    "skill_gaps": ["gap1", "gap2"],
    "strengths": ["strength1", "strength2"]
}
"""
    
    async def run(
        self,
        candidate: CandidateProfile,
        job_requirements: JobRequirements
    ) -> SkillMatchResult:
        """
        Score candidate against job requirements.
        
        Args:
            candidate: Structured candidate profile
            job_requirements: Parsed job requirements
            
        Returns:
            SkillMatchResult with scores and gaps
        """
        user_message = f"""## Candidate Profile
{candidate.model_dump_json(indent=2)}

## Job Requirements
{job_requirements.model_dump_json(indent=2)}

Analyze this candidate against the job requirements. Be strict and evidence-based. Calculate all four scores and identify gaps."""
        
        response = await self._call_llm(user_message)
        return self._parse_json_response(response, SkillMatchResult)
