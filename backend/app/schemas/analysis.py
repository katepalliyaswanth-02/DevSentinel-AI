from pydantic import BaseModel, Field
from typing import Literal


class AnalysisRequest(BaseModel):
    code: str = Field(min_length=1, max_length=50000)
    language: Literal["python"] = "python"


class Issue(BaseModel):
    title: str
    description: str
    severity: Literal["critical", "high", "medium", "low"]
    category: str
    line: int
    recommendation: str


class AnalysisResponse(BaseModel):
    language: str
    score: int
    total_lines: int
    total_issues: int
    bugs: int
    security_issues: int
    quality_issues: int
    issues: list[Issue]