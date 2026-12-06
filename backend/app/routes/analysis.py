from fastapi import APIRouter

from app.schemas.analysis import (
    AnalysisRequest,
    AnalysisResponse
)

from app.services.code_analyzer import analyze_code


router = APIRouter(
    prefix="/api/analysis",
    tags=["Code Analysis"]
)


@router.post(
    "/review",
    response_model=AnalysisResponse
)
def review_code(request: AnalysisRequest):

    return analyze_code(request.code)