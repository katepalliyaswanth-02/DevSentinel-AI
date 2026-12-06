import ast
import pytest

from fastapi import HTTPException

from app.services.test_generator import (
    generate_tests
)


def test_single_function():

    result = generate_tests(
        "def add(a, b):\n    return a + b"
    )

    assert result.total_functions == 1
    assert result.total_tests == 3


def test_multiple_functions():

    code = """
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b
"""

    result = generate_tests(code)

    assert result.total_functions == 2
    assert result.total_tests == 6


def test_no_functions():

    result = generate_tests("x = 100")

    assert result.total_functions == 0
    assert result.total_tests == 0


def test_invalid_syntax():

    with pytest.raises(HTTPException) as error:

        generate_tests("def broken(")

    assert error.value.status_code == 422


def test_generated_code_syntax():

    result = generate_tests(
        "def example():\n    return 10"
    )

    ast.parse(result.generated_tests)


def test_async_function():

    result = generate_tests(
        "async def fetch_data():\n    return 10"
    )

    assert result.functions[0].is_async is True