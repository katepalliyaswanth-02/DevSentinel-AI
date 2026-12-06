from fastapi import APIRouter

from app.schemas.test_generator import (
    TestGeneratorRequest,
    TestGeneratorResponse
)

from app.services.test_generator import (
    generate_tests
)


router = APIRouter(
    prefix="/api/tests",
    tags=["Test Generator"]
)


@router.post(
    "/generate",
    response_model=TestGeneratorResponse
)
def generate_test_cases(
    request: TestGeneratorRequest
):

    return generate_tests(
        request.code,
        request.module_name
    )