from pydantic import BaseModel, Field


class TestGeneratorRequest(BaseModel):

    code: str = Field(
        min_length=1,
        max_length=50000
    )

    module_name: str = Field(
        default="solution",
        max_length=100,
        pattern=r"^[A-Za-z_][A-Za-z0-9_]*$"
    )


class FunctionInfo(BaseModel):

    name: str
    parameters: list[str]
    line: int
    is_async: bool


class TestGeneratorResponse(BaseModel):

    total_functions: int
    total_tests: int
    functions: list[FunctionInfo]
    generated_tests: str
    framework: str = "pytest"