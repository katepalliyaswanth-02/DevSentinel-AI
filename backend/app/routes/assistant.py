from fastapi import APIRouter, HTTPException

from app.schemas.assistant import (
    AssistantRequest,
    AssistantResponse
)

from app.services.assistant_service import (
    generate_assistant_response
)


router = APIRouter(
    prefix="/api/assistant",
    tags=["Developer Assistant"]
)


@router.post(
    "/chat",
    response_model=AssistantResponse
)
def chat(request: AssistantRequest):

    if not request.message.strip():

        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    return generate_assistant_response(
        request.message
    )