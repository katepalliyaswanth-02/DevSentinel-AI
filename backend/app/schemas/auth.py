from pydantic import (
    BaseModel,
    EmailStr,
    Field,
    field_validator
)


class RegisterRequest(BaseModel):

    full_name: str = Field(
        min_length=2,
        max_length=100
    )

    email: EmailStr

    password: str = Field(
        min_length=12,
        max_length=128
    )

    @field_validator("full_name")
    @classmethod
    def validate_name(cls, value: str):

        value = value.strip()

        if len(value) < 2:

            raise ValueError(
                "Please enter your full name."
            )

        return value


class LoginRequest(BaseModel):

    email: EmailStr

    password: str = Field(
        min_length=1,
        max_length=128
    )


class UserResponse(BaseModel):

    id: int
    full_name: str
    email: EmailStr
    is_active: bool
    created_at: str


class AuthResponse(BaseModel):

    access_token: str
    token_type: str = "bearer"
    user: UserResponse