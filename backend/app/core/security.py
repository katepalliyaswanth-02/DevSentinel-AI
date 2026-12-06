import os
import jwt

from datetime import datetime, timedelta, timezone
from pathlib import Path

from dotenv import load_dotenv, dotenv_values
from pwdlib import PasswordHash
from fastapi import HTTPException


# Backend directory
BASE_DIR = Path(__file__).resolve().parents[2]

ENV_PATH = BASE_DIR / ".env"


# Load environment configuration
load_dotenv(ENV_PATH)

env_config = dotenv_values(ENV_PATH)


# JWT configuration
SECRET_KEY = (
    os.getenv("JWT_SECRET_KEY", "").strip()
    or (env_config.get("JWT_SECRET_KEY") or "").strip()
)

ALGORITHM = "HS256"

ACCESS_TOKEN_EXPIRE_MINUTES = int(
    os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
    or env_config.get("ACCESS_TOKEN_EXPIRE_MINUTES")
    or "60"
)


# Validate secret key
if (
    len(SECRET_KEY) < 32
    or SECRET_KEY in {
        "YOUR_SECRET_KEY",
        "PASTE_YOUR_GENERATED_SECRET_HERE"
    }
):

    raise RuntimeError(
        "Configure a secure JWT_SECRET_KEY in .env"
    )


# Password hashing
password_hasher = PasswordHash.recommended()


def hash_password(password: str) -> str:

    return password_hasher.hash(password)


def verify_password(
    password: str,
    password_hash: str
) -> bool:

    return password_hasher.verify(
        password,
        password_hash
    )


# Generate JWT access token
def create_access_token(user_id: int) -> str:

    now = datetime.now(timezone.utc)

    expires_at = now + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": str(user_id),
        "iat": now,
        "exp": expires_at,
        "type": "access"
    }

    return jwt.encode(
        payload,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# Validate JWT access token
def decode_access_token(token: str) -> int:

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={
                "require": ["sub", "exp", "iat"]
            }
        )

        if payload.get("type") != "access":
            raise ValueError("Invalid token type")

        user_id = int(payload["sub"])

        if user_id <= 0:
            raise ValueError("Invalid user ID")

        return user_id

    except (
        jwt.InvalidTokenError,
        ValueError,
        TypeError
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid or expired access token.",
            headers={
                "WWW-Authenticate": "Bearer"
            }
        )