"""Agent 1: Ingestion & Normalization Agent."""
from typing import Optional
from app.agents.base import BaseAgent
from app.models.candidate import CandidateProfile


class IngestionAgent(BaseAgent[CandidateProfile]):
    """
    Convert raw inputs into a structured candidate profile.
    
    Input Sources:
    - CV text or PDF content
    - LinkedIn summary (optional)
    - GitHub links (optional)
    """
    
    name = "IngestionAgent"
    description = "Parses and normalizes candidate information from various sources"
    
    @property
    def system_prompt(self) -> str:
        return """You are an expert CV/resume parser. Your job is to extract structured information from raw CV text and other sources.

RULES:
- Extract ONLY information explicitly stated in the input
- Do NOT invent or embellish any information
- If information is missing or unclear, leave the field empty or use placeholder
- Mark skills without clear evidence as having empty evidence field
- Parse dates, durations, and metrics precisely when available

OUTPUT FORMAT (JSON):
{
    "status": "COMPLETE" | "INCOMPLETE",
    "skills": [{"name": "skill name", "evidence": "where/how demonstrated", "level": null, "verification_status": "UNVERIFIED"}],
    "experience": [{"role": "title", "company": null, "duration": null, "impact": null, "metrics": null}],
    "projects": [{"name": "project name", "description": null, "tech": ["tech1", "tech2"], "outcomes": null, "url": null, "is_deployable": false}],
    "education": [{"degree": "degree name", "institution": null, "year": null, "grade": null}],
    "certifications": [{"name": "cert name", "issuer": null, "date": null, "expiry": null}],
    "summary": "professional summary from CV",
    "linkedin_url": null,
    "github_url": null
}

Set status to "INCOMPLETE" if critical sections (skills, experience) are sparse or missing.
"""
    
    async def run(
        self,
        cv_text: str,
        linkedin_summary: Optional[str] = None,
        github_urls: Optional[list[str]] = None
    ) -> CandidateProfile:
        """
        Parse CV and optional sources into structured profile.
        
        Args:
            cv_text: Raw CV text content
            linkedin_summary: Optional LinkedIn profile summary
            github_urls: Optional list of GitHub repository URLs
            
        Returns:
            Structured CandidateProfile
        """
        # Build input message
        input_parts = [f"## CV Content\n{cv_text}"]
        
        if linkedin_summary:
            input_parts.append(f"## LinkedIn Summary\n{linkedin_summary}")
        
        if github_urls:
            input_parts.append(f"## GitHub Repositories\n" + "\n".join(github_urls))
        
        user_message = "\n\n".join(input_parts)
        user_message += "\n\nParse the above information into a structured candidate profile. Extract all skills, experience, projects, education, and certifications."
        
        response = await self._call_llm(user_message)
        return self._parse_json_response(response, CandidateProfile)
