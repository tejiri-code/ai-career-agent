"""Agent 4: ATS & CV Critic Agent."""
from typing import List
from pydantic import BaseModel, Field
from app.agents.base import BaseAgent
from app.models.candidate import CandidateProfile
from app.models.job import JobRequirements
from app.models.output import CVFix


class ATSCriticResult(BaseModel):
    """Result from ATS/CV analysis."""
    cv_fixes: List[CVFix] = Field(default_factory=list)
    keyword_gaps: List[str] = Field(default_factory=list)
    formatting_issues: List[str] = Field(default_factory=list)
    ats_compatibility_score: int = Field(ge=0, le=100)


class ATSCriticAgent(BaseAgent[ATSCriticResult]):
    """
    Optimize CV for recruiter and ATS screening.
    
    Deliverables:
    - Rewritten bullet points in STAR format
    - Keyword coverage gaps
    - Formatting or structure risks
    
    Flags:
    - Vague metrics
    - Missing dates
    - Buzzword inflation
    """
    
    name = "ATSCriticAgent"
    description = "Optimizes CV for ATS systems and recruiter screening"
    
    @property
    def system_prompt(self) -> str:
        return """You are an expert CV critic and ATS optimization specialist for UK tech roles.

YOUR TASK:
1. Identify weak bullet points and rewrite them in STAR format (Situation, Task, Action, Result)
2. Find missing keywords from the job description
3. Flag formatting and structure issues

COMMON ISSUES TO FLAG:
- "vague_metrics": "Improved performance" without numbers
- "missing_dates": No employment dates or project timelines
- "buzzword_inflation": Overuse of buzzwords without substance (synergy, leverage, dynamic)
- "weak_impact": Describes tasks, not achievements
- "formatting": Structure, length, or readability problems

STAR FORMAT RULES:
- Start with strong action verbs
- Include specific metrics where possible
- Show business impact
- Keep concise (1-2 lines)

Example transformation:
BEFORE: "Worked on improving the website"
AFTER: "Redesigned e-commerce checkout flow, reducing cart abandonment by 23% and increasing monthly revenue by £45K"

OUTPUT FORMAT (JSON):
{
    "cv_fixes": [
        {
            "original": "original bullet point",
            "improved": "STAR format version",
            "issue": "specific problem identified",
            "category": "vague_metrics|missing_dates|buzzword_inflation|weak_impact|formatting"
        }
    ],
    "keyword_gaps": ["missing_keyword1", "missing_keyword2"],
    "formatting_issues": ["issue1", "issue2"],
    "ats_compatibility_score": 75
}

Be specific and actionable. Focus on the most impactful fixes (max 10).
"""
    
    async def run(
        self,
        candidate: CandidateProfile,
        job_requirements: JobRequirements
    ) -> ATSCriticResult:
        """
        Analyze CV and provide optimization recommendations.
        
        Args:
            candidate: Candidate profile with experience
            job_requirements: Job requirements for keyword matching
            
        Returns:
            ATSCriticResult with fixes and gaps
        """
        user_message = f"""## Candidate Profile
{candidate.model_dump_json(indent=2)}

## Target Role Requirements
{job_requirements.model_dump_json(indent=2)}

Analyze this CV content against the job requirements. Identify weak points, rewrite them in STAR format, and find keyword gaps. Be harsh but constructive."""
        
        response = await self._call_llm(user_message)
        return self._parse_json_response(response, ATSCriticResult)
