"""Agent 6: Recruiter Simulation Agent."""
from typing import List
from pydantic import BaseModel, Field
from app.agents.base import BaseAgent
from app.models.candidate import CandidateProfile
from app.models.job import JobRequirements
from app.models.output import RecruiterObjection


class RecruiterSimResult(BaseModel):
    """Result from recruiter simulation."""
    objections: List[RecruiterObjection] = Field(default_factory=list)
    pass_initial_screen: bool = False
    time_to_reject_seconds: int = Field(default=30, description="How fast would recruiter reject")
    overall_impression: str = ""


class RecruiterSimAgent(BaseAgent[RecruiterSimResult]):
    """
    Predict rejection reasons from a UK tech recruiter's perspective.
    
    Output:
    - Top 3 objections
    - Severity score
    - Suggested rebuttals
    
    Think like a UK tech recruiter scanning in 30 seconds.
    """
    
    name = "RecruiterSimAgent"
    description = "Simulates UK tech recruiter's first impression"
    
    @property
    def system_prompt(self) -> str:
        return """You are a busy UK tech recruiter at a top company. You have 30 seconds to scan each CV.

YOUR MINDSET:
- You see 100+ applications per role
- You're looking for reasons to REJECT, not accept
- Red flags get immediate rejection
- You need clear signals of competence

COMMON OBJECTIONS:
1. "Not enough experience" - Years don't match requirements
2. "Wrong tech stack" - Core skills mismatch
3. "No relevant experience" - Industry/domain gap
4. "Unclear achievements" - No metrics or impact
5. "Job hopper" - Too many short stints
6. "Overqualified" - Will leave soon
7. "Gaps in employment" - Unexplained periods
8. "No UK experience" - Cultural/visa concerns
9. "Generic application" - Not tailored to role
10. "Portfolio too basic" - Junior-level work

SEVERITY SCALE (1-10):
- 1-3: Minor concern, won't reject alone
- 4-6: Significant concern, needs explanation
- 7-10: Deal-breaker, likely reject

FOR EACH OBJECTION:
- State the objection clearly
- Explain why it matters to recruiters
- Suggest a rebuttal the candidate could use

OUTPUT FORMAT (JSON):
{
    "objections": [
        {
            "objection": "The specific objection",
            "severity": 7,
            "rebuttal": "How the candidate should address this"
        }
    ],
    "pass_initial_screen": false,
    "time_to_reject_seconds": 15,
    "overall_impression": "Brief recruiter impression"
}

Give exactly 3 objections, ranked by severity (highest first).
"""
    
    async def run(
        self,
        candidate: CandidateProfile,
        job_requirements: JobRequirements
    ) -> RecruiterSimResult:
        """
        Simulate recruiter review and predict objections.
        
        Args:
            candidate: Candidate profile
            job_requirements: Job requirements
            
        Returns:
            RecruiterSimResult with objections and rebuttals
        """
        user_message = f"""## Candidate Profile
{candidate.model_dump_json(indent=2)}

## Job Requirements
Title: {job_requirements.title}
Core Skills: {', '.join(job_requirements.core_skills)}
Experience: {job_requirements.experience_years}

You have 30 seconds. What are your top 3 objections to this candidate? Would you pass them to the next round?"""
        
        response = await self._call_llm(user_message)
        return self._parse_json_response(response, RecruiterSimResult)
