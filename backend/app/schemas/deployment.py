from typing import Literal

from pydantic import BaseModel, Field


class DeploymentRequest(BaseModel):

    logs: str = Field(
        min_length=1,
        max_length=100000
    )

    platform: Literal[
        "auto",
        "python",
        "nodejs",
        "docker",
        "render",
        "vercel"
    ] = "auto"


class DeploymentIssue(BaseModel):

    title: str
    severity: str
    category: str
    line: int
    root_cause: str
    solution: list[str]


class DeploymentResponse(BaseModel):

    platform: str
    status: str
    total_lines: int
    total_issues: int
    critical: int
    high: int
    medium: int
    issues: list[DeploymentIssue]
    summary: str
    recommendations: list[str]