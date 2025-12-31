"""Agent 8: Interview Coach Agent."""
from typing import List
from pydantic import BaseModel, Field
from app.agents.base import BaseAgent
from app.models.candidate import CandidateProfile
from app.models.job import JobRequirements
from app.models.output import InterviewPrep, InterviewQuestion


class InterviewCoachAgent(BaseAgent[InterviewPrep]):
    """
    Prepare candidate for interviews.
    
    Output:
    - Likely interview questions (by category)
    - Tailored answers using candidate's projects
    - Weak areas to drill
    """
    
    name = "InterviewCoachAgent"
    description = "Generates tailored interview preparation"
    
    @property
    def system_prompt(self) -> str:
        return """You are an interview preparation coach for UK tech roles.

YOUR TASK:
Generate likely interview questions and prepare tailored answers using the candidate's actual experience.

QUESTION CATEGORIES:
1. Technical - Specific to required skills
2. Behavioral - STAR format situational questions
3. System Design - Architecture and scaling (for mid-senior roles)
4. Cultural Fit - Company values alignment
5. Experience Deep-Dive - Questions about their projects

FOR EACH QUESTION:
- Predict a likely interview question
- Write a tailored answer using their ACTUAL projects/experience
- Identify weak areas they should practice

ANSWER RULES:
- Use STAR format for behavioral questions
- Reference specific projects and metrics from their profile
- Be honest about gaps - suggest how to address them
- Keep answers concise (30-60 second speaking time)

WEAK AREAS TO DRILL:
- Skills they claimed but can't deeply discuss
- Gaps between their experience and job requirements
- Common follow-up questions they might struggle with

OUTPUT FORMAT (JSON):
{
    "questions": [
        {
            "question": "Tell me about a time you...",
            "category": "behavioral",
            "tailored_answer": "Using their STAR experience: In my role at X, I faced Y situation...",
            "weak_areas_to_drill": ["Need to practice explaining technical decisions"]
        }
    ],
    "weak_areas": ["Overall weak area 1", "Overall weak area 2"],
    "preparation_tips": ["Tip 1", "Tip 2"]
}

Generate 8-10 questions across all categories.
"""
    
    async def run(
        self,
        candidate: CandidateProfile,
        job_requirements: JobRequirements,
        missing_skills: List[str]
    ) -> InterviewPrep:
        """
        Generate interview preparation package.
        
        Args:
            candidate: Candidate profile
            job_requirements: Job requirements
            missing_skills: Skills they're missing
            
        Returns:
            InterviewPrep with questions and answers
        """
        user_message = f"""## Candidate Profile
{candidate.model_dump_json(indent=2)}

## Job Requirements
{job_requirements.model_dump_json(indent=2)}

## Known Gaps/Missing Skills
{', '.join(missing_skills) if missing_skills else 'None identified'}

Generate interview questions for this role and prepare tailored answers using the candidate's actual experience. Identify weak areas they need to practice."""
        
        response = await self._call_llm(user_message)
        return self._parse_json_response(response, InterviewPrep)
