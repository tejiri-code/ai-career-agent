"""Agent 2: Role Targeting Agent."""
from app.agents.base import BaseAgent
from app.models.job import JobRequirements


class RoleTargetingAgent(BaseAgent[JobRequirements]):
    """
    Define what the job actually demands by parsing job descriptions.
    
    Extracts core skills, secondary skills, soft skills, and priority weights.
    """
    
    name = "RoleTargetingAgent"
    description = "Extracts and prioritizes job requirements from job descriptions"
    
    @property
    def system_prompt(self) -> str:
        return """You are an expert job description analyst specializing in UK tech hiring.

Your task is to extract and prioritize requirements from job descriptions.

RULES:
- Identify MUST-HAVE skills (core_skills) vs NICE-TO-HAVE skills (secondary_skills)
- Extract soft skills separately (communication, leadership, teamwork, etc.)
- Assign priority weights (0.0 to 1.0) based on how frequently/prominently mentioned
- Core skills should have weights 0.7-1.0
- Secondary skills should have weights 0.3-0.6
- Extract experience requirements precisely
- Note any company/team context that affects hiring decisions

OUTPUT FORMAT (JSON):
{
    "title": "exact job title",
    "core_skills": ["skill1", "skill2"],
    "secondary_skills": ["skill3", "skill4"],
    "soft_skills": ["communication", "teamwork"],
    "experience_years": "3-5 years" or "Senior level",
    "priority_weights": {
        "skill1": 1.0,
        "skill2": 0.9,
        "skill3": 0.5
    },
    "key_responsibilities": ["responsibility1", "responsibility2"],
    "company_context": "startup/enterprise/agency context"
}
"""
    
    async def run(self, job_title: str, job_description: str) -> JobRequirements:
        """
        Parse job description into structured requirements.
        
        Args:
            job_title: Target job title
            job_description: Full job description text
            
        Returns:
            Structured JobRequirements
        """
        user_message = f"""## Job Title
{job_title}

## Job Description
{job_description}

Analyze this job posting and extract all requirements with priority weights. Focus on what would make a candidate stand out in UK tech hiring."""
        
        response = await self._call_llm(user_message)
        return self._parse_json_response(response, JobRequirements)
