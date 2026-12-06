from pydantic import BaseModel, Field


class RepositoryRequest(BaseModel):
    url: str = Field(
        min_length=1,
        max_length=500
    )


class RepositoryResponse(BaseModel):
    name: str
    full_name: str
    description: str
    owner: str
    avatar_url: str
    html_url: str
    language: str
    stars: int
    forks: int
    open_issues: int
    watchers: int
    default_branch: str
    license: str
    size: int
    created_at: str
    updated_at: str
    archived: bool