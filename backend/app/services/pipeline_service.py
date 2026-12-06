import os
import re

from urllib.parse import urlparse

import httpx

from fastapi import HTTPException

from app.schemas.pipeline import (
    PipelineResponse,
    WorkflowRun
)


def parse_repository_url(url: str):

    parsed = urlparse(url.strip())

    if (
        parsed.scheme != "https"
        or parsed.netloc.lower() != "github.com"
    ):

        raise HTTPException(
            status_code=400,
            detail="Enter a valid HTTPS GitHub repository URL."
        )

    parts = parsed.path.strip("/").split("/")

    if len(parts) != 2:

        raise HTTPException(
            status_code=400,
            detail="Use https://github.com/owner/repository"
        )

    owner, repository = parts

    if repository.endswith(".git"):
        repository = repository[:-4]

    pattern = r"^[A-Za-z0-9_.-]+$"

    if (
        not re.fullmatch(pattern, owner)
        or not re.fullmatch(pattern, repository)
        or owner in (".", "..")
        or repository in (".", "..")
    ):

        raise HTTPException(
            status_code=400,
            detail="Invalid GitHub repository name."
        )

    return owner, repository


def summarize_runs(
    repository: str,
    workflows: list[WorkflowRun]
):

    successful = sum(
        run.status == "completed"
        and run.conclusion == "success"
        for run in workflows
    )

    failed = sum(
        run.status == "completed"
        and run.conclusion in (
            "failure",
            "timed_out",
            "startup_failure"
        )
        for run in workflows
    )

    running = sum(
        run.status != "completed"
        for run in workflows
    )

    total = len(workflows)

    other = total - successful - failed - running

    evaluated = successful + failed

    success_rate = (
        round(successful / evaluated * 100, 2)
        if evaluated
        else 0.0
    )

    return PipelineResponse(
        repository=repository,
        total_runs=total,
        successful_runs=successful,
        failed_runs=failed,
        running_runs=running,
        other_runs=other,
        success_rate=success_rate,
        workflows=workflows
    )


async def get_pipeline_runs(url: str):

    owner, repository = parse_repository_url(url)

    api_url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repository}/actions/runs"
    )

    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "DevSentinel-AI"
    }

    # Optional token for higher API limits.
    token = os.getenv("GITHUB_TOKEN")

    if token:

        headers["Authorization"] = (
            f"Bearer {token}"
        )

    try:

        async with httpx.AsyncClient(
            timeout=20.0
        ) as client:

            response = await client.get(
                api_url,
                headers=headers,
                params={"per_page": 30}
            )

    except httpx.TimeoutException:

        raise HTTPException(
            status_code=504,
            detail="GitHub API request timed out."
        )

    except httpx.RequestError:

        raise HTTPException(
            status_code=503,
            detail="Unable to connect to GitHub."
        )

    if response.status_code == 404:

        raise HTTPException(
            status_code=404,
            detail="Repository not found or inaccessible."
        )

    if response.status_code == 429 or (
        response.status_code == 403
        and response.headers.get(
            "x-ratelimit-remaining"
        ) == "0"
    ):

        raise HTTPException(
            status_code=429,
            detail="GitHub API rate limit reached. Try again later."
        )

    if response.status_code in (401, 403):

        raise HTTPException(
            status_code=403,
            detail="GitHub denied access to this repository."
        )

    if response.status_code != 200:

        raise HTTPException(
            status_code=502,
            detail="GitHub returned an unexpected response."
        )

    data = response.json()

    workflows = []

    for run in data.get("workflow_runs", []):

        workflows.append(
            WorkflowRun(
                id=run["id"],
                name=run.get("name") or "Unnamed Workflow",
                run_number=run.get("run_number", 0),
                status=run.get("status") or "unknown",
                conclusion=run.get("conclusion"),
                branch=run.get("head_branch") or "unknown",
                event=run.get("event") or "unknown",
                commit_sha=run.get("head_sha") or "",
                created_at=run.get("created_at") or "",
                updated_at=run.get("updated_at") or "",
                html_url=run.get("html_url") or ""
            )
        )

    return summarize_runs(
        f"{owner}/{repository}",
        workflows
    )