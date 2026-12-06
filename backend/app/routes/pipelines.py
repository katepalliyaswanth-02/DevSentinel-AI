from fastapi import APIRouter

from app.schemas.pipeline import (
    PipelineRequest,
    PipelineResponse
)

from app.services.pipeline_service import (
    get_pipeline_runs
)


router = APIRouter(
    prefix="/api/pipelines",
    tags=["CI/CD Pipelines"]
)


@router.post(
    "/monitor",
    response_model=PipelineResponse
)
async def monitor_pipelines(
    request: PipelineRequest
):

    return await get_pipeline_runs(
        request.url
    )