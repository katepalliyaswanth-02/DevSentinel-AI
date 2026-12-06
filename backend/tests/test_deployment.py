from app.services.deployment_service import (
    analyze_deployment,
    detect_platform
)


def test_missing_python_module():

    result = analyze_deployment(
        "ModuleNotFoundError: No module named 'fastapi'"
    )

    assert result.total_issues == 1
    assert result.high == 1
    assert result.platform == "python"


def test_missing_environment_variable():

    result = analyze_deployment(
        "DATABASE_URL environment variable not set"
    )

    assert result.critical == 1
    assert result.status == "action_required"


def test_port_binding_error():

    result = analyze_deployment(
        "No open ports detected"
    )

    assert result.critical == 1
    assert result.issues[0].category == "Networking"


def test_typescript_error():

    result = analyze_deployment(
        "src/App.tsx:15 - error TS2305"
    )

    assert result.total_issues == 1

    assert result.issues[0].title == (
        "TypeScript Compilation Error"
    )


def test_duplicate_errors():

    logs = """
ModuleNotFoundError: No module named 'fastapi'
ModuleNotFoundError: No module named 'uvicorn'
"""

    result = analyze_deployment(logs)

    assert result.total_issues == 1


def test_no_known_errors():

    result = analyze_deployment(
        "Application startup complete"
    )

    assert result.total_issues == 0

    assert result.status == "no_known_issues"


def test_platform_detection():

    assert detect_platform(
        "Vercel deployment started"
    ) == "vercel"

    assert detect_platform(
        "Dockerfile build started"
    ) == "docker"

    assert detect_platform(
        "==> Deploying application"
    ) == "render"


def test_manual_platform():

    result = analyze_deployment(
        "Application startup complete",
        platform="render"
    )

    assert result.platform == "render"


def test_severity_order():

    logs = """
ModuleNotFoundError: No module named 'fastapi'
No open ports detected
Build failed
"""

    result = analyze_deployment(logs)

    assert result.total_issues == 3

    assert result.issues[0].severity == "critical"
    assert result.issues[1].severity == "high"
    assert result.issues[2].severity == "medium"