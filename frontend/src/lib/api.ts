const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

import { AnalysisRequest, AnalysisResponse } from "@/types/api";

export async function analyzeCandidate(request: AnalysisRequest): Promise<AnalysisResponse> {
    const response = await fetch(`${API_URL}/analyze`, {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify(request),
    });

    if (!response.ok) {
        const error = await response.json().catch(() => ({ detail: "Unknown error" }));
        throw new Error(error.detail || `HTTP error ${response.status}`);
    }

    return response.json();
}

export async function analyzeCandidatePDF(
    file: File,
    jobTitle: string,
    jobDescription: string,
    linkedinSummary?: string,
    githubUrls?: string
): Promise<AnalysisResponse> {
    const formData = new FormData();
    formData.append("cv_file", file);
    formData.append("job_title", jobTitle);
    formData.append("job_description", jobDescription);

    if (linkedinSummary) {
        formData.append("linkedin_summary", linkedinSummary);
    }
    if (githubUrls) {
        formData.append("github_urls", githubUrls);
    }

    const response = await fetch(`${API_URL}/analyze-pdf`, {
        method: "POST",
        body: formData,
    });

    if (!response.ok) {
        const error = await response.json().catch(() => ({ detail: "Unknown error" }));
        throw new Error(error.detail || `HTTP error ${response.status}`);
    }

    return response.json();
}

export async function checkHealth(): Promise<{ status: string; api_key_configured: boolean; model: string }> {
    const response = await fetch(`${API_URL}/health`);
    return response.json();
}
