from pydantic import BaseModel, Field


class PipelineRequest(BaseModel):

    url: str = Field(
        min_length=10,
        max_length=500
    )


class WorkflowRun(BaseModel):

    id: int
    name: str
    run_number: int
    status: str
    conclusion: str | None = None
    branch: str
    event: str
    commit_sha: str
    created_at: str
    updated_at: str
    html_url: str


class PipelineResponse(BaseModel):

    repository: str
    total_runs: int
    successful_runs: int
    failed_runs: int
    running_runs: int
    other_runs: int
    success_rate: float
    workflows: list[WorkflowRun]