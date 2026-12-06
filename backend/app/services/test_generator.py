import ast
import keyword

from fastapi import HTTPException

from app.schemas.test_generator import (
    FunctionInfo,
    TestGeneratorResponse
)


def generate_tests(
    code: str,
    module_name: str = "solution"
) -> TestGeneratorResponse:

    if not module_name.isidentifier() or keyword.iskeyword(module_name):
        raise HTTPException(
            status_code=422,
            detail="Invalid Python module name."
        )

    try:

        tree = ast.parse(code)

    except SyntaxError as error:

        raise HTTPException(
            status_code=422,
            detail=(
                f"Python syntax error at line "
                f"{error.lineno}: {error.msg}"
            )
        )

    functions = []

    test_blocks = [
        "import pytest",
        "import importlib",
        "",
        f"MODULE_NAME = {module_name!r}",
        "",
        "# Review the source code before running these tests.",
        "# Replace TODO values with meaningful test cases.",
        ""
    ]

    total_tests = 0

    for node in tree.body:

        if not isinstance(
            node,
            (ast.FunctionDef, ast.AsyncFunctionDef)
        ):
            continue

        parameters = [
            argument.arg
            for argument in (
                node.args.posonlyargs
                + node.args.args
                + node.args.kwonlyargs
            )
        ]

        if node.args.vararg:
            parameters.append(
                "*" + node.args.vararg.arg
            )

        if node.args.kwarg:
            parameters.append(
                "**" + node.args.kwarg.arg
            )

        is_async = isinstance(
            node,
            ast.AsyncFunctionDef
        )

        functions.append(
            FunctionInfo(
                name=node.name,
                parameters=parameters,
                line=node.lineno,
                is_async=is_async
            )
        )

        test_name = (
            f"{node.name}_{node.lineno}"
        )

        # Test 1: Verify function availability

        test_blocks.extend([
            "",
            f"def test_{test_name}_exists():",
            "    module = importlib.import_module(MODULE_NAME)",
            f"    assert callable(getattr(module, {node.name!r}))",
            ""
        ])

        total_tests += 1

        # Test 2: Normal input template

        test_blocks.extend([
            "",
            f"def test_{test_name}_valid_input():",
            '    pytest.skip("TODO: provide valid inputs and expected output")',
            f"    # Function: {node.name}",
            f"    # Parameters: {', '.join(parameters)}",
            "    # Arrange: prepare input values",
            "    # Act: call the function",
            "    # Assert: compare actual and expected results",
            ""
        ])

        total_tests += 1

        # Test 3: Edge case template

        test_blocks.extend([
            "",
            f"def test_{test_name}_edge_case():",
            '    pytest.skip("TODO: define a meaningful edge case")',
            "    # Consider empty inputs, boundary values",
            "    # and invalid inputs where appropriate.",
            ""
        ])

        total_tests += 1

    if not functions:

        test_blocks.append(
            "# No top-level Python functions were found."
        )

    return TestGeneratorResponse(
        total_functions=len(functions),
        total_tests=total_tests,
        functions=functions,
        generated_tests="\n".join(test_blocks),
        framework="pytest"
    )