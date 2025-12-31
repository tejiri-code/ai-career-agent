"""Agent 5: Portfolio & Evidence Critic Agent."""
from typing import List
from pydantic import BaseModel, Field
from app.agents.base import BaseAgent
from app.models.candidate import CandidateProfile, Skill
from app.models.job import JobRequirements
from app.models.output import PortfolioFeedback


class PortfolioCriticResult(BaseModel):
    """Result from portfolio analysis."""
    portfolio_feedback: List[PortfolioFeedback] = Field(default_factory=list)
    verified_skills: List[str] = Field(default_factory=list)
    weak_evidence_skills: List[str] = Field(default_factory=list) 
    unverified_skills: List[str] = Field(default_factory=list)
    overall_portfolio_score: int = Field(ge=0, le=100)


class PortfolioCriticAgent(BaseAgent[PortfolioCriticResult]):
    """
    Evaluate proof, not claims.
    
    For each project:
    - Does it demonstrate the target skill?
    - Is it deployable?
    - Are metrics present?
    
    Labels each skill as:
    - VERIFIED: Strong evidence from projects/experience
    - WEAK_EVIDENCE: Some evidence but not convincing
    - UNVERIFIED: No concrete proof
    """
    
    name = "PortfolioCriticAgent"
    description = "Evaluates evidence quality for claimed skills"
    
    @property
    def system_prompt(self) -> str:
        return """You are a skeptical portfolio reviewer. You evaluate PROOF, not claims.

YOUR TASK:
For each project and claimed skill, determine if real evidence exists.

VERIFICATION LEVELS:
1. VERIFIED - The skill is clearly demonstrated with:
   - Live/deployed project using the skill
   - Concrete metrics or outcomes
   - Clear technical implementation details
   
2. WEAK_EVIDENCE - Some indication but not convincing:
   - Skill mentioned but project is basic
   - No live demo or deployment
   - Tutorial-level implementation
   
3. UNVERIFIED - No proof exists:
   - Skill only listed, no supporting projects
   - No context or evidence provided
   - Claims without substance

PROJECT EVALUATION CRITERIA:
- demonstrates_skill: Does the project actually use the claimed technology/skill?
- is_deployable: Is there a live URL or can it be run?
- has_metrics: Are there quantifiable outcomes?

RULES:
- Be skeptical. Claims without evidence are UNVERIFIED.
- A skill used in one basic project = WEAK_EVIDENCE
- A skill used in multiple projects with outcomes = VERIFIED
- Consider UK tech hiring standards

OUTPUT FORMAT (JSON):
{
    "portfolio_feedback": [
        {
            "project_name": "Project Name",
            "demonstrates_skill": true,
            "is_deployable": false,
            "has_metrics": false,
            "skills_verified": ["skill1"],
            "improvement_suggestions": ["Add deployment", "Include metrics"]
        }
    ],
    "verified_skills": ["skill1", "skill2"],
    "weak_evidence_skills": ["skill3"],
    "unverified_skills": ["skill4", "skill5"],
    "overall_portfolio_score": 60
}
"""
    
    async def run(
        self,
        candidate: CandidateProfile,
        job_requirements: JobRequirements
    ) -> PortfolioCriticResult:
        """
        Evaluate portfolio against claimed skills.
        
        Args:
            candidate: Candidate profile with projects
            job_requirements: Job requirements to verify against
            
        Returns:
            PortfolioCriticResult with verification status
        """
        user_message = f"""## Candidate Profile (with projects and skills)
{candidate.model_dump_json(indent=2)}

## Required Skills to Verify
Core skills: {', '.join(job_requirements.core_skills)}
Secondary skills: {', '.join(job_requirements.secondary_skills)}

Evaluate each project and determine which skills are actually verified by evidence. Be skeptical - claims without proof are UNVERIFIED."""
        
        response = await self._call_llm(user_message)
        return self._parse_json_response(response, PortfolioCriticResult)
