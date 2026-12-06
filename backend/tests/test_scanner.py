from app.schemas.analysis import AnalysisRequest

from app.routes.scanner import (
    detect_bugs,
    security_scan
)


def test_bug_detection():
    request = AnalysisRequest(
        code="result = 100 / 0"
    )

    result = detect_bugs(request)

    assert result.bugs == 1
    assert result.score == 85


def test_mutable_default_argument():
    request = AnalysisRequest(
        code="def example(items=[]):\n    return items"
    )

    result = detect_bugs(request)

    assert result.bugs == 1


def test_clean_bug_scan():
    request = AnalysisRequest(
        code="number = 100"
    )

    result = detect_bugs(request)

    assert result.total_issues == 0
    assert result.score == 100


def test_security_scan():
    request = AnalysisRequest(
        code='eval("2 + 2")'
    )

    result = security_scan(request)

    assert result.security_issues >= 1


def test_hardcoded_password():
    request = AnalysisRequest(
        code='password = "demo123"'
    )

    result = security_scan(request)

    assert result.security_issues >= 1


def test_security_invalid_syntax():
    request = AnalysisRequest(
        code="def broken("
    )

    result = security_scan(request)

    assert result.bugs == 1