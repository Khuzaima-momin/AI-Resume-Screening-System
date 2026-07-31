from pydantic import BaseModel, EmailStr, Field


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


class ResetPasswordRequest(BaseModel):
    token: str = Field(..., min_length=20)

    password: str = Field(
        ...,
        min_length=8,
        max_length=128
    )

    confirm_password: str = Field(
        ...,
        min_length=8,
        max_length=128
    )