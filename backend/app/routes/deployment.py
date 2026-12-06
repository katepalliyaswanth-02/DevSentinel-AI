from fastapi import APIRouter

from app.schemas.deployment import (
    DeploymentRequest,
    DeploymentResponse
)

from app.services.deployment_service import (
    analyze_deployment
)


router = APIRouter(
    prefix="/api/deployment",
    tags=["Deployment Analyzer"]
)


@router.post(
    "/analyze",
    response_model=DeploymentResponse
)
def analyze_deployment_logs(
    request: DeploymentRequest
):

    return analyze_deployment(
        request.logs,
        request.platform
    )