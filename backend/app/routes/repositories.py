from fastapi import APIRouter

from app.schemas.repository import (
    RepositoryRequest,
    RepositoryResponse
)

from app.services.github_service import get_repository


router = APIRouter(
    prefix="/api/repositories",
    tags=["GitHub Repositories"]
)


@router.post(
    "/connect",
    response_model=RepositoryResponse
)
async def connect_repository(
    request: RepositoryRequest
):

    return await get_repository(request.url)