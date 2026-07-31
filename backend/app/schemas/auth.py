from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
)


# ==========================================================
# Common Password Validation
# ==========================================================

class PasswordValidator(BaseModel):
    """
    Shared password validation model.
    """

    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
        examples=["StrongPassword123!"],
    )

    @field_validator("password")
    @classmethod
    def validate_password(
        cls,
        value: str,
    ) -> str:

        if len(value) < 8:
            raise ValueError(
                "Password must contain at least 8 characters."
            )

        if not any(c.isupper() for c in value):
            raise ValueError(
                "Password must contain at least one uppercase letter."
            )

        if not any(c.islower() for c in value):
            raise ValueError(
                "Password must contain at least one lowercase letter."
            )

        if not any(c.isdigit() for c in value):
            raise ValueError(
                "Password must contain at least one number."
            )

        return value


# ==========================================================
# JWT Token Response
# ==========================================================

class Token(BaseModel):
    """
    JWT token returned after login.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    access_token: str = Field(
        ...,
        description="JWT Access Token",
    )

    token_type: str = Field(
        default="bearer",
        description="Authentication type",
    )


# ==========================================================
# JWT Payload
# ==========================================================

class TokenData(BaseModel):
    """
    JWT payload.
    """

    email: Optional[EmailStr] = None
# ==========================================================
# Forgot Password Request
# ==========================================================

class ForgotPasswordRequest(BaseModel):
    """
    Request schema for forgot password.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    email: EmailStr = Field(
        ...,
        description="Registered email address",
        examples=["john.doe@example.com"],
    )


# ==========================================================
# Reset Password Request
# ==========================================================

class ResetPasswordRequest(PasswordValidator):
    """
    Request schema for resetting password.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    token: str = Field(
        ...,
        min_length=32,
        max_length=512,
        description="Password reset token",
        examples=[
            "6e2f1d84b2d44b9fae3f0f73e4b7b6b3"
        ],
    )

    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
        description="New account password",
        examples=["StrongPassword123!"],
    )


# ==========================================================
# Authentication Success Response
# ==========================================================

class AuthMessage(BaseModel):
    """
    Generic authentication response.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    message: str = Field(
        ...,
        examples=[
            "Operation completed successfully."
        ],
    )    