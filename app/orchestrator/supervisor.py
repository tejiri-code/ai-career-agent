"""Supervisor: Orchestrates all agents in the career evaluation pipeline."""
import logging
from typing import Optional, List
from app.agents import (
    IngestionAgent,
    RoleTargetingAgent,
    SkillMatchAgent,
    ATSCriticAgent,
    PortfolioCriticAgent,
    RecruiterSimAgent,
    RoadmapAgent,
    InterviewCoachAgent
)
from app.models.output import (
    AnalysisRequest,
    AnalysisResponse,
    FitSummary
)

logger = logging.getLogger(__name__)


class Supervisor:
    """
    Coordinates all 8 agents in sequence to produce career guidance.
    
    Pipeline:
    1. Ingestion → CandidateProfile
    2. Role Targeting → JobRequirements
    3. Skill Match → Scores + Gaps
    4. ATS Critic → CV Fixes (parallel)
    5. Portfolio Critic → Evidence Status (parallel)
    6. Recruiter Sim → Objections (parallel)
    7. Roadmap → Improvement Plan
    8. Interview Coach → Prep Package
    """
    
    def __init__(self):
        """Initialize all agents."""
        self.ingestion = IngestionAgent()
        self.role_targeting = RoleTargetingAgent()
        self.skill_match = SkillMatchAgent()
        self.ats_critic = ATSCriticAgent()
        self.portfolio_critic = PortfolioCriticAgent()
        self.recruiter_sim = RecruiterSimAgent()
        self.roadmap = RoadmapAgent()
        self.interview_coach = InterviewCoachAgent()
    
    async def analyze(self, request: AnalysisRequest) -> AnalysisResponse:
        """
        Run full career analysis pipeline.
        
        Args:
            request: Analysis request with CV and job details
            
        Returns:
            Complete AnalysisResponse with all agent outputs
        """
        logger.info("Starting career analysis pipeline")
        
        # Step 1: Parse CV into structured profile
        logger.info("Agent 1: Ingestion - Parsing CV")
        candidate = await self.ingestion.run(
            cv_text=request.cv_text or "",
            linkedin_summary=request.linkedin_summary,
            github_urls=request.github_urls
        )
        logger.info(f"Parsed profile with {len(candidate.skills)} skills, {len(candidate.experience)} experiences")
        
        # Step 2: Parse job requirements
        logger.info("Agent 2: Role Targeting - Parsing job description")
        job_requirements = await self.role_targeting.run(
            job_title=request.job_title,
            job_description=request.job_description
        )
        logger.info(f"Extracted {len(job_requirements.core_skills)} core skills")
        
        # Step 3: Calculate fit scores
        logger.info("Agent 3: Skill Match - Calculating scores")
        skill_result = await self.skill_match.run(
            candidate=candidate,
            job_requirements=job_requirements
        )
        logger.info(f"Skill match: {skill_result.scores.skill_match}%, Hiring risk: {skill_result.scores.hiring_risk}%")
        
        # Steps 4-6: Run in parallel (independent of each other)
        logger.info("Agents 4-6: Running ATS, Portfolio, Recruiter critics in parallel")
        
        import asyncio
        ats_task = self.ats_critic.run(candidate=candidate, job_requirements=job_requirements)
        portfolio_task = self.portfolio_critic.run(candidate=candidate, job_requirements=job_requirements)
        recruiter_task = self.recruiter_sim.run(candidate=candidate, job_requirements=job_requirements)
        
        ats_result, portfolio_result, recruiter_result = await asyncio.gather(
            ats_task, portfolio_task, recruiter_task
        )
        
        logger.info(f"ATS score: {ats_result.ats_compatibility_score}%")
        logger.info(f"Portfolio score: {portfolio_result.overall_portfolio_score}%")
        logger.info(f"Recruiter pass: {recruiter_result.pass_initial_screen}")
        
        # Step 7: Generate roadmap
        logger.info("Agent 7: Roadmap - Creating improvement plan")
        roadmap_result = await self.roadmap.run(
            missing_skills=skill_result.missing_critical_skills,
            skill_gaps=skill_result.skill_gaps,
            current_scores={
                "skill_match": skill_result.scores.skill_match,
                "evidence_strength": skill_result.scores.evidence_strength,
                "portfolio_readiness": skill_result.scores.portfolio_readiness
            },
            job_requirements=f"{job_requirements.title} - Core: {', '.join(job_requirements.core_skills)}"
        )
        logger.info(f"Generated {len(roadmap_result.weeks)}-week roadmap")
        
        # Step 8: Interview preparation
        logger.info("Agent 8: Interview Coach - Preparing interview package")
        interview_prep = await self.interview_coach.run(
            candidate=candidate,
            job_requirements=job_requirements,
            missing_skills=skill_result.missing_critical_skills
        )
        logger.info(f"Generated {len(interview_prep.questions)} interview questions")
        
        # Generate fit summary
        fit_summary = self._generate_fit_summary(
            skill_result=skill_result,
            recruiter_result=recruiter_result,
            portfolio_result=portfolio_result
        )
        
        # Compile final response
        response = AnalysisResponse(
            fit_summary=fit_summary,
            scores=skill_result.scores,
            cv_fixes=ats_result.cv_fixes,
            portfolio_feedback=portfolio_result.portfolio_feedback,
            recruiter_objections=recruiter_result.objections,
            roadmap=roadmap_result.weeks,
            interview_prep=interview_prep,
            missing_critical_skills=skill_result.missing_critical_skills
        )
        
        logger.info("Career analysis complete")
        return response
    
    def _generate_fit_summary(
        self,
        skill_result,
        recruiter_result,
        portfolio_result
    ) -> FitSummary:
        """Generate the overall fit summary."""
        score = skill_result.scores.skill_match
        
        # Determine readiness
        if score >= 80 and skill_result.scores.hiring_risk <= 30:
            readiness = "STRONG_FIT"
        elif score >= 60:
            readiness = "COMPETITIVE"
        elif score >= 40:
            readiness = "NEEDS_WORK"
        else:
            readiness = "NOT_READY"
        
        # Interview probability
        if recruiter_result.pass_initial_screen and score >= 70:
            interview_prob = "HIGH"
        elif score >= 50:
            interview_prob = "MEDIUM"
        else:
            interview_prob = "LOW"
        
        # Biggest risk
        biggest_risk = "No significant risks identified"
        if recruiter_result.objections:
            biggest_risk = recruiter_result.objections[0].objection
        elif skill_result.missing_critical_skills:
            biggest_risk = f"Missing critical skills: {', '.join(skill_result.missing_critical_skills[:3])}"
        
        # Fastest improvement
        if skill_result.scores.portfolio_readiness < skill_result.scores.skill_match:
            fastest_lever = "Improve portfolio with deployed projects demonstrating core skills"
        elif skill_result.scores.evidence_strength < 50:
            fastest_lever = "Add quantifiable metrics and outcomes to CV bullet points"
        elif skill_result.missing_critical_skills:
            fastest_lever = f"Learn: {skill_result.missing_critical_skills[0]}"
        else:
            fastest_lever = "Tailor CV more specifically to the job requirements"
        
        summary_text = f"""
**Overall Readiness: {readiness}**

Your skill match score is {score}/100 with a hiring risk of {skill_result.scores.hiring_risk}/100.

**Biggest Hiring Risk:** {biggest_risk}

**Fastest Improvement:** {fastest_lever}

**Portfolio Status:** {portfolio_result.overall_portfolio_score}/100 - {'Strong evidence' if portfolio_result.overall_portfolio_score >= 70 else 'Needs more deployed projects with metrics'}

**Interview Probability:** {interview_prob}
""".strip()
        
        return FitSummary(
            overall_readiness=readiness,
            biggest_hiring_risk=biggest_risk,
            fastest_improvement_lever=fastest_lever,
            interview_probability=interview_prob,
            summary_text=summary_text
        )
