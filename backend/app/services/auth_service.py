import sqlite3

from fastapi import HTTPException

from app.core.database import get_connection

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

from app.schemas.auth import (
    RegisterRequest,
    LoginRequest,
    UserResponse,
    AuthResponse
)


DUMMY_PASSWORD_HASH = hash_password(
    "not-a-real-user-password"
)


def serialize_user(user) -> UserResponse:

    return UserResponse(
        id=user["id"],
        full_name=user["full_name"],
        email=user["email"],
        is_active=bool(user["is_active"]),
        created_at=user["created_at"]
    )


def get_user_by_id(user_id: int):

    with get_connection() as connection:

        user = connection.execute(
            """
            SELECT *
            FROM users
            WHERE id = ?
            """,
            (user_id,)
        ).fetchone()

    return user


def get_user_by_email(email: str):

    with get_connection() as connection:

        user = connection.execute(
            """
            SELECT *
            FROM users
            WHERE email = ?
            """,
            (email.strip().lower(),)
        ).fetchone()

    return user


def register_user(
    request: RegisterRequest
) -> AuthResponse:

    email = str(request.email).strip().lower()

    if get_user_by_email(email):

        raise HTTPException(
            status_code=409,
            detail="An account with this email already exists."
        )

    password_hash = hash_password(
        request.password
    )

    try:

        with get_connection() as connection:

            cursor = connection.execute(
                """
                INSERT INTO users (
                    full_name,
                    email,
                    password_hash
                )
                VALUES (?, ?, ?)
                """,
                (
                    request.full_name,
                    email,
                    password_hash
                )
            )

            user_id = cursor.lastrowid

    except sqlite3.IntegrityError:

        raise HTTPException(
            status_code=409,
            detail="Unable to create account. Email may already exist."
        )

    user = get_user_by_id(user_id)

    return AuthResponse(
        access_token=create_access_token(user_id),
        user=serialize_user(user)
    )


def login_user(
    request: LoginRequest
) -> AuthResponse:

    user = get_user_by_email(
        str(request.email)
    )

    stored_hash = (
        user["password_hash"]
        if user
        else DUMMY_PASSWORD_HASH
    )

    password_valid = verify_password(
        request.password,
        stored_hash
    )

    if (
        not user
        or not password_valid
        or not user["is_active"]
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password.",
            headers={
                "WWW-Authenticate": "Bearer"
            }
        )

    return AuthResponse(
        access_token=create_access_token(
            user["id"]
        ),
        user=serialize_user(user)
    )