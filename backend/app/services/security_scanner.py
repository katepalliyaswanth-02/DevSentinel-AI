import json
import subprocess
import sys
import tempfile

from pathlib import Path

from fastapi import HTTPException

from app.schemas.analysis import Issue
from app.services.code_analyzer import (
    analyze_code,
    build_result
)


def scan_security(code: str):

    # Run our existing static analysis engine
    analysis = analyze_code(code)

    issues = [
        issue
        for issue in analysis.issues
        if issue.category == "security"
    ]

    # Return syntax errors before running Bandit
    syntax_errors = [
        issue
        for issue in analysis.issues
        if issue.title == "Python syntax error"
    ]

    if syntax_errors:
        return build_result(code, syntax_errors)

    # Create a temporary source code file
    with tempfile.TemporaryDirectory() as directory:

        source_file = Path(directory) / "source.py"

        source_file.write_text(
            code,
            encoding="utf-8"
        )

        try:

            process = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "bandit",
                    "-f",
                    "json",
                    "-q",
                    str(source_file)
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=30,
                shell=False
            )

        except subprocess.TimeoutExpired:

            raise HTTPException(
                status_code=504,
                detail="Security scan timed out."
            )

        except OSError:

            raise HTTPException(
                status_code=503,
                detail="Security scanner is unavailable."
            )

        if process.returncode not in (0, 1):

            raise HTTPException(
                status_code=503,
                detail="Bandit security scanner failed."
            )

        try:

            report = json.loads(process.stdout)

        except json.JSONDecodeError:

            raise HTTPException(
                status_code=503,
                detail="Unable to read the security scan report."
            )

        if report.get("errors"):

            raise HTTPException(
                status_code=422,
                detail="Bandit could not analyze the source code."
            )

        severity_map = {
            "HIGH": "high",
            "MEDIUM": "medium",
            "LOW": "low"
        }

        for finding in report.get("results", []):

            test_id = finding.get(
                "test_id",
                "UNKNOWN"
            )

            test_name = finding.get(
                "test_name",
                "security_issue"
            )

            line = finding.get(
                "line_number",
                1
            )

            severity = severity_map.get(
                finding.get("issue_severity"),
                "low"
            )

            # Avoid common duplicate findings
            if test_id in ("B105", "B106", "B107"):

                duplicate = any(
                    issue.line == line
                    and issue.title ==
                    "Potential hardcoded credential"
                    for issue in issues
                )

                if duplicate:
                    continue

            if test_id == "B307":

                duplicate = any(
                    issue.line == line
                    and issue.title ==
                    "Unsafe code execution"
                    for issue in issues
                )

                if duplicate:
                    continue

            issues.append(
                Issue(
                    title=(
                        test_name
                        .replace("_", " ")
                        .title()
                    ),
                    description=finding.get(
                        "issue_text",
                        "Potential security vulnerability."
                    ),
                    severity=severity,
                    category="security",
                    line=line,
                    recommendation=(
                        f"Review Bandit rule {test_id} "
                        "and replace insecure patterns "
                        "with safer alternatives."
                    )
                )
            )

    return build_result(code, issues)