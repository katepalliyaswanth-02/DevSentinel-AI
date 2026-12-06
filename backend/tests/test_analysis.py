from app.services.code_analyzer import analyze_code


def test_clean_code():
    result = analyze_code("x = 10")

    assert result.score == 100
    assert result.total_issues == 0


def test_division_by_zero():
    result = analyze_code("x = 10 / 0")

    assert result.bugs == 1
    assert result.score < 100


def test_hardcoded_password():
    result = analyze_code(
        'password = "demo123"'
    )

    assert result.security_issues == 1


def test_invalid_syntax():
    result = analyze_code("def broken(")

    assert result.bugs == 1


def test_unsafe_execution():
    result = analyze_code('eval("2 + 2")')

    assert result.security_issues == 1


def test_mutable_default():
    result = analyze_code(
        "def example(items=[]):\n    return items"
    )

    assert result.bugs == 1