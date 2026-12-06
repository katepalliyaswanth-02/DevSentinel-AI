import re
from urllib.parse import urlparse

import httpx

from fastapi import HTTPException

from app.schemas.repository import RepositoryResponse


def parse_repository_url(url: str):

    parsed = urlparse(url.strip())

    if (
        parsed.scheme != "https"
        or parsed.netloc.lower() not in (
            "github.com",
            "www.github.com"
        )
    ):
        raise HTTPException(
            status_code=400,
            detail="Enter a valid HTTPS GitHub repository URL."
        )

    parts = parsed.path.strip("/").split("/")

    if len(parts) != 2:
        raise HTTPException(
            status_code=400,
            detail="Use the format https://github.com/owner/repository"
        )

    owner = parts[0]
    repository = parts[1].removesuffix(".git")

    if not re.fullmatch(r"[A-Za-z0-9-]+", owner):
        raise HTTPException(
            status_code=400,
            detail="Invalid repository owner."
        )

    if (
        not re.fullmatch(
            r"[A-Za-z0-9_.-]+",
            repository
        )
        or repository in (".", "..")
    ):
        raise HTTPException(
            status_code=400,
            detail="Invalid repository name."
        )

    return owner, repository


async def get_repository(url: str):

    owner, repository = parse_repository_url(url)

    api_url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repository}"
    )

    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "DevSentinel-AI"
    }

    try:

        async with httpx.AsyncClient(
            timeout=15.0
        ) as client:

            response = await client.get(
                api_url,
                headers=headers
            )

    except httpx.RequestError:

        raise HTTPException(
            status_code=503,
            detail="Unable to connect to GitHub."
        )

    if response.status_code == 404:

        raise HTTPException(
            status_code=404,
            detail="Repository not found or not publicly accessible."
        )

    if response.status_code in (403, 429):

        raise HTTPException(
            status_code=429,
            detail="GitHub API access restricted or rate limit reached."
        )

    if response.status_code != 200:

        raise HTTPException(
            status_code=502,
            detail="GitHub returned an unexpected response."
        )

    data = response.json()

    license_data = data.get("license") or {}

    return RepositoryResponse(
        name=data["name"],
        full_name=data["full_name"],
        description=data.get("description") or "",
        owner=data["owner"]["login"],
        avatar_url=data["owner"]["avatar_url"],
        html_url=data["html_url"],
        language=data.get("language") or "Unknown",
        stars=data.get("stargazers_count", 0),
        forks=data.get("forks_count", 0),
        open_issues=data.get("open_issues_count", 0),
        watchers=data.get("subscribers_count", 0),
        default_branch=data.get("default_branch", "main"),
        license=license_data.get("name", "Not specified"),
        size=data.get("size", 0),
        created_at=data["created_at"],
        updated_at=data["updated_at"],
        archived=data.get("archived", False)
    )