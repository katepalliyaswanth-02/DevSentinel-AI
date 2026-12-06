from typing import Literal

from pydantic import BaseModel, Field


class DocumentationRequest(BaseModel):

    documentation_type: Literal[
        "readme",
        "python",
        "api",
        "installation"
    ] = "readme"

    project_name: str = Field(
        min_length=1,
        max_length=100
    )

    description: str = Field(
        default="",
        max_length=5000
    )

    tech_stack: str = Field(
        default="",
        max_length=1000
    )

    features: str = Field(
        default="",
        max_length=5000
    )

    repository_url: str = Field(
        default="",
        max_length=500
    )

    source_code: str = Field(
        default="",
        max_length=50000
    )


class DocumentationResponse(BaseModel):

    project_name: str
    documentation_type: str
    filename: str
    content: str
    total_lines: int
    word_count: int
    sections: int