"""FastAPI application entry point."""
import logging
from fastapi import FastAPI, HTTPException, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from contextlib import asynccontextmanager

from app.config import get_settings
from app.models.output import AnalysisRequest, AnalysisResponse
from app.orchestrator import Supervisor
from app.utils import extract_text_from_pdf, is_valid_pdf

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    settings = get_settings()
    if not settings.groq_api_key:
        logger.warning("GROQ_API_KEY not set. API calls will fail.")
    else:
        logger.info("AI Career Agent starting up...")
        logger.info(f"Using model: {settings.groq_model}")
    yield
    logger.info("AI Career Agent shutting down...")


app = FastAPI(
    title="AI Career Agent",
    description="Multi-agent system for career evaluation and guidance",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize supervisor
supervisor = Supervisor()


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    settings = get_settings()
    return {
        "status": "healthy",
        "api_key_configured": bool(settings.groq_api_key),
        "model": settings.groq_model
    }


@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_candidate(request: AnalysisRequest):
    """
    Run full career analysis pipeline.
    
    Provide CV text, job title, and job description to receive:
    - Fit scores and summary
    - CV improvement recommendations
    - Portfolio feedback
    - Recruiter objections with rebuttals
    - Improvement roadmap
    - Interview preparation
    """
    settings = get_settings()
    if not settings.groq_api_key:
        raise HTTPException(
            status_code=500,
            detail="GROQ_API_KEY not configured"
        )
    
    if not request.cv_text:
        raise HTTPException(
            status_code=400,
            detail="CV text is required. Provide cv_text or use /analyze-pdf endpoint."
        )
    
    if not request.job_description:
        raise HTTPException(
            status_code=400,
            detail="Job description is required"
        )
    
    try:
        logger.info(f"Starting analysis for role: {request.job_title}")
        result = await supervisor.analyze(request)
        logger.info("Analysis completed successfully")
        return result
    except Exception as e:
        logger.error(f"Analysis failed: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )


@app.post("/analyze-pdf", response_model=AnalysisResponse)
async def analyze_candidate_pdf(
    cv_file: UploadFile = File(..., description="CV in PDF format"),
    job_title: str = Form(..., description="Target job title"),
    job_description: str = Form(..., description="Full job description"),
    linkedin_summary: Optional[str] = Form(None, description="LinkedIn summary text"),
    github_urls: Optional[str] = Form(None, description="Comma-separated GitHub URLs")
):
    """
    Run career analysis with PDF CV upload.
    
    Upload a PDF CV and provide job details to receive comprehensive career guidance.
    """
    settings = get_settings()
    if not settings.groq_api_key:
        raise HTTPException(
            status_code=500,
            detail="GROQ_API_KEY not configured"
        )
    
    # Validate file type
    if not cv_file.filename.lower().endswith('.pdf'):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported"
        )
    
    # Read and parse PDF
    try:
        pdf_bytes = await cv_file.read()
        
        if not is_valid_pdf(pdf_bytes):
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file"
            )
        
        cv_text = extract_text_from_pdf(pdf_bytes)
        
        if not cv_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Could not extract text from PDF. Ensure it's not image-only."
            )
        
        logger.info(f"Extracted {len(cv_text)} characters from PDF")
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"PDF parsing failed: {str(e)}")
        raise HTTPException(
            status_code=400,
            detail=f"Failed to parse PDF: {str(e)}"
        )
    
    # Parse GitHub URLs
    github_list = None
    if github_urls:
        github_list = [url.strip() for url in github_urls.split(",") if url.strip()]
    
    # Build request
    request = AnalysisRequest(
        cv_text=cv_text,
        job_title=job_title,
        job_description=job_description,
        linkedin_summary=linkedin_summary,
        github_urls=github_list
    )
    
    try:
        logger.info(f"Starting PDF analysis for role: {job_title}")
        result = await supervisor.analyze(request)
        logger.info("PDF analysis completed successfully")
        return result
    except Exception as e:
        logger.error(f"Analysis failed: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
