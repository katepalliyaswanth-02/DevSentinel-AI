import ast
from app.schemas.analysis import Issue, AnalysisResponse


def analyze_code(code: str) -> AnalysisResponse:

    issues = []

    def add_issue(
        title,
        description,
        severity,
        category,
        line,
        recommendation
    ):
        issues.append(
            Issue(
                title=title,
                description=description,
                severity=severity,
                category=category,
                line=line,
                recommendation=recommendation
            )
        )

    try:
        tree = ast.parse(code)

    except SyntaxError as error:

        add_issue(
            "Python syntax error",
            error.msg,
            "critical",
            "bug",
            error.lineno or 1,
            "Correct the Python syntax before running the code."
        )

        return build_result(code, issues)

    for node in ast.walk(tree):

        # Detect dangerous function calls
        if isinstance(node, ast.Call):

            if isinstance(node.func, ast.Name):

                if node.func.id in ("eval", "exec"):

                    add_issue(
                        "Unsafe code execution",
                        f"Use of {node.func.id}() may execute untrusted code.",
                        "high",
                        "security",
                        node.lineno,
                        "Avoid executing untrusted input."
                    )

        # Detect hardcoded credentials
        if isinstance(node, ast.Assign):

            for target in node.targets:

                if isinstance(target, ast.Name):

                    sensitive_names = (
                        "password",
                        "api_key",
                        "secret_key",
                        "access_token"
                    )

                    if (
                        any(
                            name in target.id.lower()
                            for name in sensitive_names
                        )
                        and isinstance(node.value, ast.Constant)
                        and isinstance(node.value.value, str)
                        and node.value.value
                    ):

                        add_issue(
                            "Potential hardcoded credential",
                            "A sensitive value appears to be stored in source code.",
                            "high",
                            "security",
                            node.lineno,
                            "Use environment variables or a secrets manager."
                        )

        # Detect empty exception handlers
        if isinstance(node, ast.ExceptHandler):

            if (
                len(node.body) == 1
                and isinstance(node.body[0], ast.Pass)
            ):

                add_issue(
                    "Silent exception handler",
                    "Exceptions are ignored without handling or logging.",
                    "medium",
                    "bug",
                    node.lineno,
                    "Handle the exception or log the error."
                )

            if node.type is None:

                add_issue(
                    "Broad exception handler",
                    "A bare except statement catches all exceptions.",
                    "medium",
                    "quality",
                    node.lineno,
                    "Catch specific exception types."
                )

        # Detect missing function documentation
        if isinstance(
            node,
            (ast.FunctionDef, ast.AsyncFunctionDef)
        ):

            if not ast.get_docstring(node):

                add_issue(
                    "Missing function documentation",
                    f"Function '{node.name}' has no docstring.",
                    "low",
                    "quality",
                    node.lineno,
                    "Add a descriptive function docstring."
                )

        # Detect mutable default arguments
        if isinstance(
            node,
            (ast.FunctionDef, ast.AsyncFunctionDef)
        ):

            defaults = (
                node.args.defaults
                + node.args.kw_defaults
            )

            for default in defaults:

                if isinstance(
                    default,
                    (ast.List, ast.Dict, ast.Set)
                ):

                    add_issue(
                        "Mutable default argument",
                        "Mutable default values can persist between calls.",
                        "medium",
                        "bug",
                        node.lineno,
                        "Use None and initialize the value inside the function."
                    )

        # Detect constant division by zero
        if isinstance(node, ast.BinOp):

            if isinstance(
                node.op,
                (ast.Div, ast.FloorDiv, ast.Mod)
            ):

                if (
                    isinstance(node.right, ast.Constant)
                    and node.right.value == 0
                ):

                    add_issue(
                        "Division by zero",
                        "This operation uses zero as the divisor.",
                        "high",
                        "bug",
                        node.lineno,
                        "Ensure the divisor is not zero."
                    )

    # Check line length
    for number, line in enumerate(
        code.splitlines(),
        start=1
    ):

        if len(line) > 120:

            add_issue(
                "Long source code line",
                "This line exceeds 120 characters.",
                "low",
                "quality",
                number,
                "Split the line into smaller readable statements."
            )

    return build_result(code, issues)


def build_result(code, issues):

    penalties = {
        "critical": 25,
        "high": 15,
        "medium": 8,
        "low": 3
    }

    score = max(
        0,
        100 - sum(
            penalties[issue.severity]
            for issue in issues
        )
    )

    issues.sort(
        key=lambda issue: (
            -penalties[issue.severity],
            issue.line
        )
    )

    return AnalysisResponse(
        language="python",
        score=score,
        total_lines=len(code.splitlines()),
        total_issues=len(issues),
        bugs=sum(
            issue.category == "bug"
            for issue in issues
        ),
        security_issues=sum(
            issue.category == "security"
            for issue in issues
        ),
        quality_issues=sum(
            issue.category == "quality"
            for issue in issues
        ),
        issues=issues
    )