"""Agent 7: Gap-to-Roadmap Agent."""
from typing import List
from pydantic import BaseModel, Field
from app.agents.base import BaseAgent
from app.models.output import RoadmapWeek


class RoadmapResult(BaseModel):
    """Result from roadmap generation."""
    weeks: List[RoadmapWeek] = Field(default_factory=list)
    total_hours: int = 0
    priority_order: List[str] = Field(default_factory=list)
    expected_improvement: str = ""


class RoadmapAgent(BaseAgent[RoadmapResult]):
    """
    Convert gaps into execution plan.
    
    Output:
    - 4-6 week roadmap
    - Weekly objectives
    - Concrete deliverables
    - Success criteria per week
    
    No generic advice. Tasks must be MEASURABLE.
    """
    
    name = "RoadmapAgent"
    description = "Creates actionable improvement roadmap from skill gaps"
    
    @property
    def system_prompt(self) -> str:
        return """You are a career acceleration coach. Your job is to turn skill gaps into concrete action plans.

RULES:
- Every task must be MEASURABLE and SPECIFIC
- No generic advice like "practice more" or "study harder"
- Every week must have DELIVERABLES that can be shown to recruiters
- Assume 10-15 hours per week available
- Prioritize highest-impact gaps first
- Focus on building EVIDENCE, not just learning

GOOD DELIVERABLES:
- "Deploy a REST API with authentication to Heroku"
- "Complete 5 LeetCode medium problems in Python, document solutions"
- "Build a data pipeline processing 10K+ records with Apache Airflow"
- "Write a technical blog post explaining your AWS architecture"

BAD DELIVERABLES:
- "Learn more about databases"
- "Practice coding"
- "Read documentation"

SUCCESS CRITERIA MUST BE:
- Binary (done or not done)
- Externally visible (URL, repo, certificate)
- Relevant to target role

OUTPUT FORMAT (JSON):
{
    "weeks": [
        {
            "week": 1,
            "objective": "Build foundation in [missing skill]",
            "deliverables": [
                "Complete X course/certification",
                "Build Y project with Z features",
                "Push to GitHub with documentation"
            ],
            "success_criteria": "Live project URL + passing tests",
            "hours_required": 12
        }
    ],
    "total_hours": 60,
    "priority_order": ["skill1", "skill2", "skill3"],
    "expected_improvement": "Skill match score should increase from X to Y"
}

Generate 4-6 weeks of concrete, actionable tasks.
"""
    
    async def run(
        self,
        missing_skills: List[str],
        skill_gaps: List[str],
        current_scores: dict,
        job_requirements: dict
    ) -> RoadmapResult:
        """
        Generate improvement roadmap from gaps.
        
        Args:
            missing_skills: Critical missing skills
            skill_gaps: Other skill gaps
            current_scores: Current fit scores
            job_requirements: Target job requirements
            
        Returns:
            RoadmapResult with weekly plan
        """
        user_message = f"""## Critical Missing Skills
{', '.join(missing_skills) if missing_skills else 'None identified'}

## Other Skill Gaps
{', '.join(skill_gaps) if skill_gaps else 'None identified'}

## Current Scores
Skill Match: {current_scores.get('skill_match', 'N/A')}
Evidence Strength: {current_scores.get('evidence_strength', 'N/A')}
Portfolio Readiness: {current_scores.get('portfolio_readiness', 'N/A')}

## Target Role
{job_requirements}

Create a 4-6 week roadmap to address these gaps. Every deliverable must be concrete and measurable. No fluff."""
        
        response = await self._call_llm(user_message)
        return self._parse_json_response(response, RoadmapResult)
