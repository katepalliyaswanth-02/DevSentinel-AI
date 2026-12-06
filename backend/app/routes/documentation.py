from fastapi import APIRouter

from app.schemas.documentation import (
    DocumentationRequest,
    DocumentationResponse
)

from app.services.documentation_service import (
    generate_documentation
)


router = APIRouter(
    prefix="/api/documentation",
    tags=["Documentation Generator"]
)


@router.post(
    "/generate",
    response_model=DocumentationResponse
)
def generate_docs(request: DocumentationRequest):

    return generate_documentation(request)