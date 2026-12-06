import pytest

from fastapi import HTTPException

from app.schemas.documentation import DocumentationRequest
from app.services.documentation_service import generate_documentation


def test_readme_generation():

    request = DocumentationRequest(
        documentation_type="readme",
        project_name="Demo Project",
        description="A sample application",
        tech_stack="Python, React",
        features="Authentication, Dashboard"
    )

    result = generate_documentation(request)

    assert result.filename == "README.md"
    assert "# Demo Project" in result.content
    assert "Authentication" in result.content


def test_python_function_documentation():

    request = DocumentationRequest(
        documentation_type="python",
        project_name="Calculator",
        source_code=(
            "def add(a, b):\n"
            '    """Add two numbers."""\n'
            "    return a + b"
        )
    )

    result = generate_documentation(request)

    assert "def add(a, b)" in result.content
    assert "Add two numbers." in result.content


def test_python_class_documentation():

    request = DocumentationRequest(
        documentation_type="python",
        project_name="Inventory",
        source_code=(
            "class Product:\n"
            "    def get_price(self):\n"
            "        return 100"
        )
    )

    result = generate_documentation(request)

    assert "Product" in result.content
    assert "get_price" in result.content


def test_invalid_python_code():

    request = DocumentationRequest(
        documentation_type="python",
        project_name="Invalid Code",
        source_code="def broken("
    )

    with pytest.raises(HTTPException) as error:
        generate_documentation(request)

    assert error.value.status_code == 400


def test_missing_python_code():

    request = DocumentationRequest(
        documentation_type="python",
        project_name="Empty Project"
    )

    with pytest.raises(HTTPException):
        generate_documentation(request)


def test_api_documentation():

    request = DocumentationRequest(
        documentation_type="api",
        project_name="Demo API"
    )

    result = generate_documentation(request)

    assert result.filename == "API_DOCUMENTATION.md"
    assert "HTTP Status Codes" in result.content
    assert "Authentication" in result.content


def test_installation_guide():

    request = DocumentationRequest(
        documentation_type="installation",
        project_name="Full Stack App",
        tech_stack="React, FastAPI, Python"
    )

    result = generate_documentation(request)

    assert "npm install" in result.content
    assert "requirements.txt" in result.content
    assert result.filename == "INSTALLATION.md"


def test_documentation_statistics():

    request = DocumentationRequest(
        documentation_type="readme",
        project_name="Demo"
    )

    result = generate_documentation(request)

    assert result.total_lines > 0
    assert result.word_count > 0
    assert result.sections > 0


def test_function_signature():

    request = DocumentationRequest(
        documentation_type="python",
        project_name="Signature Demo",
        source_code=(
            "def example(a: int, b=2, *, c=True) -> int:\n"
            "    return a + b"
        )
    )

    result = generate_documentation(request)

    assert (    
        "def example(a: int, b=2, *, c=True) -> int"
        in result.content
    )