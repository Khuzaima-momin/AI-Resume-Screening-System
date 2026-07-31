import logging

from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status,
)
from sqlalchemy.orm import Session

from app.dependencies import get_db

from app.schemas.user import (
    UserCreate,
    UserLogin,
    UserResponse,
)

from app.schemas.auth import Token

from app.schemas.password import (
    ForgotPasswordRequest,
    ResetPasswordRequest,
)

from app.services.auth_service import AuthService


# ==========================================================
# Logging
# ==========================================================

logger = logging.getLogger(__name__)


# ==========================================================
# Router Configuration
# ==========================================================

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


# ==========================================================
# Register Recruiter
# ==========================================================

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register recruiter",
    description=(
        "Create a new recruiter account and "
        "send an email verification link."
    ),
)
async def register(
    user: UserCreate,
    db: Session = Depends(get_db),
):
    """
    Register a recruiter account.
    """

    try:

        logger.info(
            "Register request received for %s",
            user.email,
        )

        return await AuthService.register_user(
            db=db,
            user=user,
        )

    except ValueError as exc:

        logger.warning(str(exc))

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        )
# ==========================================================
# Recruiter Login
# ==========================================================

@router.post(
    "/login",
    response_model=Token,
    status_code=status.HTTP_200_OK,
    summary="Login recruiter",
    description=(
        "Authenticate a recruiter and return a JWT "
        "access token."
    ),
)
def login(
    user: UserLogin,
    db: Session = Depends(get_db),
):
    """
    Authenticate recruiter credentials.
    """

    try:

        logger.info(
            "Login attempt for %s",
            user.email,
        )

        token = AuthService.login_user(
            db=db,
            email=user.email,
            password=user.password,
        )

        if token is None:

            logger.warning(
                "Invalid login attempt for %s",
                user.email,
            )

            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password.",
            )

        logger.info(
            "Login successful for %s",
            user.email,
        )

        return token

    except ValueError as exc:

        logger.warning(str(exc))

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc),
        )

    except Exception as exc:

        logger.exception(
            "Unexpected login error."
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error.",
        )    
# ==========================================================
# Forgot Password
# ==========================================================

@router.post(
    "/forgot-password",
    status_code=status.HTTP_200_OK,
    summary="Forgot Password",
    description=(
        "Generate a password reset link and send "
        "it to the user's email address."
    ),
)
async def forgot_password(
    request: ForgotPasswordRequest,
    db: Session = Depends(get_db),
):
    """
    Send password reset email.

    Note:
        For security reasons, this endpoint always
        returns the same response regardless of
        whether the email exists.
    """

    try:

        logger.info(
            "Password reset requested for %s",
            request.email,
        )

        await AuthService.forgot_password(
            db=db,
            email=request.email,
        )

        logger.info(
            "Password reset process completed for %s",
            request.email,
        )

        return {
            "message": (
                "If an account with that email exists, "
                "a password reset link has been sent."
            )
        }

    except Exception:

        logger.exception(
            "Unexpected error while processing "
            "forgot password request."
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error.",
        )  
# ==========================================================
# Reset Password
# ==========================================================

@router.post(
    "/reset-password",
    status_code=status.HTTP_200_OK,
    summary="Reset Password",
    description=(
        "Reset the user's password using a valid "
        "password reset token."
    ),
)
def reset_password(
    request: ResetPasswordRequest,
    db: Session = Depends(get_db),
):
    """
    Reset user password.
    """

    try:

        logger.info(
            "Password reset attempt using token."
        )

        response = AuthService.reset_password(
            db=db,
            token=request.token,
            new_password=request.new_password,
        )

        logger.info(
            "Password reset completed successfully."
        )

        return response

    except ValueError as exc:

        logger.warning(str(exc))

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        )

    except Exception:

        logger.exception(
            "Unexpected error while resetting password."
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error.",
        )


# ==========================================================
# Verify Email
# ==========================================================

@router.get(
    "/verify-email",
    status_code=status.HTTP_200_OK,
    summary="Verify Email",
    description=(
        "Verify a recruiter's email address using "
        "the verification token."
    ),
)
def verify_email(
    token: str,
    db: Session = Depends(get_db),
):
    """
    Verify recruiter email.
    """

    try:

        logger.info(
            "Email verification requested."
        )

        response = AuthService.verify_email(
            db=db,
            token=token,
        )

        logger.info(
            "Email verified successfully."
        )

        return response

    except ValueError as exc:

        logger.warning(str(exc))

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        )

    except Exception:

        logger.exception(
            "Unexpected error during email verification."
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error.",
        )      
# ==========================================================
# Resend Verification Email
# ==========================================================

@router.post(
    "/resend-verification",
    status_code=status.HTTP_200_OK,
    summary="Resend Verification Email",
    description=(
        "Generate and send a new email verification "
        "link to an unverified recruiter account."
    ),
)
async def resend_verification_email(
    request: ForgotPasswordRequest,
    db: Session = Depends(get_db),
):
    """
    Resend email verification link.

    Notes
    -----
    • Returns the same response even if the account
      does not exist.
    • Prevents email enumeration attacks.
    """

    try:

        logger.info(
            "Verification email requested for %s",
            request.email,
        )

        response = (
            await AuthService.resend_verification_email(
                db=db,
                email=request.email,
            )
        )

        logger.info(
            "Verification email process completed."
        )

        return response

    except ValueError as exc:

        logger.warning(str(exc))

        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        )

    except Exception:

        logger.exception(
            "Unexpected error while resending verification email."
        )

        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error.",
        )    