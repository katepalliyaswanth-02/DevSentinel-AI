from fastapi import APIRouter

from app.schemas.analysis import (
    AnalysisRequest,
    AnalysisResponse
)

from app.services.code_analyzer import (
    analyze_code,
    build_result
)

from app.services.security_scanner import (
    scan_security
)


router = APIRouter(
    prefix="/api/scanner",
    tags=["Developer Scanners"]
)


@router.post(
    "/bugs",
    response_model=AnalysisResponse
)
def detect_bugs(request: AnalysisRequest):

    result = analyze_code(request.code)

    bugs = [
        issue
        for issue in result.issues
        if issue.category == "bug"
    ]

    return build_result(
        request.code,
        bugs
    )


@router.post(
    "/security",
    response_model=AnalysisResponse
)
def security_scan(request: AnalysisRequest):

    return scan_security(request.code)