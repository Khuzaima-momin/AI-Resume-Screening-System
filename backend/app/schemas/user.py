from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    EmailStr,
    Field,
    field_validator,
)


# ==========================================================
# Base User Schema
# ==========================================================

class UserBase(BaseModel):
    """
    Common user fields.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    full_name: str = Field(
        ...,
        min_length=2,
        max_length=100,
        description="Recruiter's full name",
        examples=["John Doe"],
    )

    email: EmailStr = Field(
        ...,
        description="Recruiter email",
        examples=["john@example.com"],
    )

    # ==================================================
    # Validate Name
    # ==================================================

    @field_validator("full_name")
    @classmethod
    def validate_name(
        cls,
        value: str,
    ):

        value = value.strip()

        if len(value) < 2:

            raise ValueError(
                "Full name is too short."
            )

        return value


# ==========================================================
# User Registration
# ==========================================================

class UserCreate(UserBase):
    """
    Registration schema.
    """

    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
        description="Account password",
        examples=["StrongPassword123!"],
    )

    # ==================================================
    # Validate Password
    # ==================================================

    @field_validator("password")
    @classmethod
    def validate_password(
        cls,
        value: str,
    ):

        if len(value) < 8:

            raise ValueError(
                "Password must contain at least 8 characters."
            )

        if not any(c.isupper() for c in value):

            raise ValueError(
                "Password must contain an uppercase letter."
            )

        if not any(c.islower() for c in value):

            raise ValueError(
                "Password must contain a lowercase letter."
            )

        if not any(c.isdigit() for c in value):

            raise ValueError(
                "Password must contain a number."
            )

        return value
# ==========================================================
# User Login
# ==========================================================

class UserLogin(BaseModel):
    """
    Login request schema.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    email: EmailStr = Field(
        ...,
        description="Registered email address",
        examples=["john@example.com"],
    )

    password: str = Field(
        ...,
        min_length=8,
        max_length=128,
        description="Account password",
        examples=["StrongPassword123!"],
    )


# ==========================================================
# User Update
# ==========================================================

class UserUpdate(BaseModel):
    """
    Update recruiter profile.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    full_name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100,
        description="Recruiter's full name",
        examples=["John Doe"],
    )

    email: Optional[EmailStr] = Field(
        default=None,
        description="Recruiter's email",
        examples=["john@example.com"],
    )

    @field_validator("full_name")
    @classmethod
    def validate_name(
        cls,
        value: Optional[str],
    ):

        if value is None:
            return value

        value = value.strip()

        if len(value) < 2:

            raise ValueError(
                "Full name is too short."
            )

        return value


# ==========================================================
# User Response
# ==========================================================

class UserResponse(UserBase):
    """
    User information returned by API.
    """

    id: int = Field(
        ...,
        description="User ID",
    )

    role: str = Field(
        ...,
        description="User role",
        examples=["recruiter"],
    )

    is_active: bool = Field(
        ...,
        description="Email verification status",
    )

    created_at: datetime = Field(
        ...,
        description="Account creation time",
    )

    model_config = ConfigDict(
        from_attributes=True
    )    

# ==========================================================
# Public User Profile
# ==========================================================

class UserProfile(UserResponse):
    """
    Complete recruiter profile.
    """

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Public User Information
# ==========================================================

class UserPublic(BaseModel):
    """
    Safe public information that can be shared.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    id: int = Field(
        ...,
        description="User ID",
    )

    full_name: str = Field(
        ...,
        description="Recruiter full name",
    )

    role: str = Field(
        ...,
        description="User role",
    )


# ==========================================================
# Generic Success Message
# ==========================================================

class UserMessage(BaseModel):
    """
    Standard success response.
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


# ==========================================================
# Email Availability Response
# ==========================================================

class EmailAvailability(BaseModel):
    """
    Used to check whether an email address is available.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    email: EmailStr

    available: bool

    message: str


# ==========================================================
# Account Status Response
# ==========================================================

class UserStatus(BaseModel):
    """
    Account status information.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    is_active: bool

    role: str

    created_at: datetime


# ==========================================================
# Change Password Schema
# ==========================================================

class ChangePassword(BaseModel):
    """
    Password change request.
    """

    model_config = ConfigDict(
        from_attributes=True
    )

    current_password: str = Field(
        ...,
        min_length=8,
        max_length=128,
    )

    new_password: str = Field(
        ...,
        min_length=8,
        max_length=128,
    )

    @field_validator("new_password")
    @classmethod
    def validate_new_password(
        cls,
        value: str,
    ):

        if not any(c.isupper() for c in value):
            raise ValueError(
                "Password must contain an uppercase letter."
            )

        if not any(c.islower() for c in value):
            raise ValueError(
                "Password must contain a lowercase letter."
            )

        if not any(c.isdigit() for c in value):
            raise ValueError(
                "Password must contain a number."
            )

        return value    