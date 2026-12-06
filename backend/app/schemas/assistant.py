from pydantic import BaseModel, Field


class AssistantRequest(BaseModel):

    message: str = Field(
        min_length=1,
        max_length=10000
    )


class AssistantResponse(BaseModel):

    answer: str
    category: str
    matched: bool
    suggestions: list[str]
    engine: str = "knowledge-based"