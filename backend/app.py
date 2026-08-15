"""FastAPI Application Server for AI Detector for Admissions Essays.

Provides REST API endpoints for essay analysis, presets, failure case forensics,
and serves the modern frontend web application.
"""

import os
from pathlib import Path
from typing import Dict, Any, Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from backend.detector.engine import AdmissionsAIDetector
from backend.dataset.benchmark_data import BENCHMARK_DATASET
from backend.dataset.failure_cases import FAILURE_CASES

app = FastAPI(
    title="Admissions AI Detector API",
    description="Admissions-grade AI detection engine with granular span attribution, honest calibrated accuracy, and ESL bias mitigation.",
    version="2.0.0"
)

# Enable CORS for local development flexibility
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from fastapi.responses import Response

# Instantiate the detection engine
detector = AdmissionsAIDetector()


class EssayAnalysisRequest(BaseModel):
    text: str = Field(..., description="The admissions essay plain text to analyze", min_length=1)


class EssayAnalysisResponse(BaseModel):
    summary: Dict[str, Any]
    bias_mitigation: Dict[str, Any]
    honest_reporting_disclosure: Dict[str, Any]
    sentences: list
    document_details: Dict[str, Any]


@app.get("/favicon.ico", include_in_schema=False)
async def favicon_endpoint():
    """Favicon endpoint to prevent 404 logs."""
    return Response(status_code=204)


@app.post("/api/analyze", response_model=EssayAnalysisResponse)
async def analyze_essay_endpoint(payload: EssayAnalysisRequest):
    """Analyze a pasted admissions essay and return multi-dimensional diagnostics."""
    if not payload.text.strip():
        raise HTTPException(status_code=400, detail="Essay text cannot be empty.")
    
    try:
        results = detector.analyze_essay(payload.text)
        return results
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis engine error: {str(e)}")


@app.get("/api/presets")
async def get_presets():
    """Return preset benchmark essays for interactive exploration."""
    return {"presets": BENCHMARK_DATASET}


@app.get("/api/failure-cases")
async def get_failure_cases():
    """Return the 3 documented confident failure cases and their forensic breakdowns."""
    return {"failure_cases": FAILURE_CASES}


@app.get("/api/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "service": "admissions-ai-detector", "version": "2.0.0"}


# Mount static frontend directory
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"

if FRONTEND_DIR.exists():
    app.mount("/", StaticFiles(directory=str(FRONTEND_DIR), html=True), name="frontend")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("backend.app:app", host="127.0.0.1", port=8000, reload=True)
