from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from app.schemas.auth import (
    RegisterRequest,
    LoginRequest,
    AuthResponse,
    UserResponse
)

from app.services.auth_service import (
    register_user,
    login_user,
    get_user_by_id,
    serialize_user
)

from app.core.security import decode_access_token


router = APIRouter(
    prefix="/api/auth",
    tags=["Authentication"]
)


bearer_scheme = HTTPBearer(
    auto_error=False
)


def get_current_user(
    credentials: HTTPAuthorizationCredentials | None
    = Depends(bearer_scheme)
) -> UserResponse:

    if credentials is None:

        raise HTTPException(
            status_code=401,
            detail="Authentication required.",
            headers={
                "WWW-Authenticate": "Bearer"
            }
        )

    user_id = decode_access_token(
        credentials.credentials
    )

    user = get_user_by_id(user_id)

    if not user or not user["is_active"]:

        raise HTTPException(
            status_code=401,
            detail="User account is unavailable."
        )

    return serialize_user(user)


@router.post(
    "/register",
    response_model=AuthResponse,
    status_code=201
)
def register(request: RegisterRequest):

    return register_user(request)


@router.post(
    "/login",
    response_model=AuthResponse
)
def login(request: LoginRequest):

    return login_user(request)


@router.get(
    "/me",
    response_model=UserResponse
)
def current_user(
    user: UserResponse = Depends(get_current_user)
):

    return user