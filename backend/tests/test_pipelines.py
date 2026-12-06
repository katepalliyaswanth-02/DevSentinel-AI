import pytest

from fastapi import HTTPException

from app.schemas.pipeline import WorkflowRun

from app.services.pipeline_service import (
    parse_repository_url,
    summarize_runs
)


def create_run(status, conclusion):

    return WorkflowRun(
        id=1,
        name="Test Workflow",
        run_number=1,
        status=status,
        conclusion=conclusion,
        branch="main",
        event="push",
        commit_sha="abc123",
        created_at="2026-01-01T10:00:00Z",
        updated_at="2026-01-01T10:05:00Z",
        html_url="https://github.com/example/demo/actions"
    )


def test_valid_repository_url():

    owner, repository = parse_repository_url(
        "https://github.com/fastapi/fastapi"
    )

    assert owner == "fastapi"
    assert repository == "fastapi"


def test_git_extension():

    owner, repository = parse_repository_url(
        "https://github.com/example/demo.git"
    )

    assert repository == "demo"


def test_invalid_domain():

    with pytest.raises(HTTPException):

        parse_repository_url(
            "https://example.com/owner/repository"
        )


def test_invalid_repository_path():

    with pytest.raises(HTTPException):

        parse_repository_url(
            "https://github.com/example"
        )


def test_pipeline_summary():

    workflows = [
        create_run("completed", "success"),
        create_run("completed", "success"),
        create_run("completed", "failure"),
        create_run("in_progress", None),
        create_run("completed", "cancelled")
    ]

    result = summarize_runs(
        "example/demo",
        workflows
    )

    assert result.total_runs == 5
    assert result.successful_runs == 2
    assert result.failed_runs == 1
    assert result.running_runs == 1
    assert result.other_runs == 1
    assert result.success_rate == 66.67


def test_empty_workflows():

    result = summarize_runs(
        "example/demo",
        []
    )

    assert result.total_runs == 0
    assert result.success_rate == 0.0