from datetime import datetime, timedelta
import re
import secrets
import logging

from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError

from app.database.models import User
from app.schemas.user import UserCreate
from app.services.email_service import EmailService
from app.core.config import settings

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
    generate_reset_token,
)


# ==========================================================
# Logger
# ==========================================================

logger = logging.getLogger(__name__)


class AuthService:
    """
    ==========================================================
    Enterprise Authentication Service

    Features
    --------
    ✓ Secure Registration
    ✓ Email Verification
    ✓ Professional Login
    ✓ Password Reset
    ✓ Resend Verification
    ✓ Database Rollback
    ✓ Email Normalization
    ✓ Password Validation
    ✓ Secure Token Generation
    ✓ Production Logging

    NOTE:
    Response structure is intentionally preserved
    to avoid breaking the frontend.
    ==========================================================
    """

    # ==========================================================
    # Configuration
    # ==========================================================

    PASSWORD_MIN_LENGTH = 8

    VERIFICATION_TOKEN_EXPIRY_HOURS = 24

    RESET_TOKEN_EXPIRY_MINUTES = 30

    # ==========================================================
    # Helper
    # Normalize Email
    # ==========================================================

    @staticmethod
    def _normalize_email(email: str) -> str:

        if not email:
            return ""

        return email.strip().lower()

    # ==========================================================
    # Helper
    # Password Validation
    # ==========================================================

    @classmethod
    def _validate_password(
        cls,
        password: str,
    ):

        if len(password) < cls.PASSWORD_MIN_LENGTH:

            raise ValueError(
                f"Password must contain at least "
                f"{cls.PASSWORD_MIN_LENGTH} characters."
            )

        if not re.search(r"[A-Z]", password):

            raise ValueError(
                "Password must contain at least one uppercase letter."
            )

        if not re.search(r"[a-z]", password):

            raise ValueError(
                "Password must contain at least one lowercase letter."
            )

        if not re.search(r"\d", password):

            raise ValueError(
                "Password must contain at least one number."
            )

    # ==========================================================
    # Helper
    # Current UTC Time
    # ==========================================================

    @staticmethod
    def _utc_now():

        return datetime.utcnow()

    # ==========================================================
    # Helper
    # Verification Expiry
    # ==========================================================

    @classmethod
    def _verification_expiry(cls):

        return (

            cls._utc_now()

            + timedelta(

                hours=cls.VERIFICATION_TOKEN_EXPIRY_HOURS

            )

        )

    # ==========================================================
    # Helper
    # Reset Expiry
    # ==========================================================

    @classmethod
    def _reset_expiry(cls):

        return (

            cls._utc_now()

            + timedelta(

                minutes=cls.RESET_TOKEN_EXPIRY_MINUTES

            )

        )

    # ==========================================================
    # Register User
    # ==========================================================

    @staticmethod
    async def register_user(
        db: Session,
        user: UserCreate,
    ):
        # ==================================================
        # Normalize Email
        # ==================================================

        email = AuthService._normalize_email(
            user.email
        )

        # ==================================================
        # Validate Password
        # ==================================================

        AuthService._validate_password(
            user.password
        )

        try:

            # ==================================================
            # Check Existing User
            # ==================================================

            existing_user = (

                db.query(User)

                .filter(

                    User.email == email

                )

                .first()

            )

            if existing_user:

                raise ValueError(

                    "Email already exists."

                )

            # ==================================================
            # Generate Verification Token
            # ==================================================

            verification_token = (

                generate_reset_token()

            )

            verification_expire = (

                AuthService._verification_expiry()

            )

            # ==================================================
            # Create User
            # ==================================================

            new_user = User(

                full_name=user.full_name.strip(),

                email=email,

                password=hash_password(

                    user.password

                ),

                role="recruiter",

                is_active=False,

                verification_token=verification_token,

                verification_token_expires=verification_expire,

            )

            # ==================================================
            # Save User
            # ==================================================

            db.add(

                new_user

            )

            db.commit()

            db.refresh(

                new_user

            )

            # ==================================================
            # Generate Verification Link
            # ==================================================

            verification_link = (

                f"{settings.FRONTEND_URL}"

                f"/verify-email.html"

                f"?token={verification_token}"

            )

            # ==================================================
            # Send Verification Email
            # ==================================================

            await EmailService.send_verification_email(

                email=new_user.email,

                verification_link=verification_link,

            )

            logger.info(

                "New recruiter registered: %s",

                new_user.email,

            )

            return new_user

        except SQLAlchemyError as e:

            db.rollback()

            logger.exception(

                "Database error during registration."

            )

            raise ValueError(

                "Unable to create account."

            )

        except Exception:

            db.rollback()

            raise

    # ==========================================================
    # Verify Email
    # ==========================================================

    @staticmethod
    def verify_email(
        db: Session,
        token: str,
    ):   
        # ==================================================
        # Find User
        # ==================================================

        try:

            user = (

                db.query(User)

                .filter(

                    User.verification_token == token

                )

                .first()

            )

            if user is None:

                raise ValueError(

                    "Invalid verification link."

                )

            # ==================================================
            # Validate Token Expiry
            # ==================================================

            expires = user.verification_token_expires

            if expires is None:

                raise ValueError(

                    "Verification link has expired."

                )

            # Convert timezone-aware datetime
            # to naive datetime for comparison

            if expires.tzinfo is not None:

                expires = expires.replace(

                    tzinfo=None

                )

            if expires < AuthService._utc_now():

                raise ValueError(

                    "Verification link has expired."

                )

            # ==================================================
            # Already Verified
            # ==================================================

            if user.is_active:

                return {

                    "message":

                    "Email already verified."

                }

            # ==================================================
            # Activate Account
            # ==================================================

            user.is_active = True

            user.verification_token = None

            user.verification_token_expires = None

            db.commit()

            logger.info(

                "Email verified successfully: %s",

                user.email,

            )

            return {

                "message":

                "Email verified successfully."

            }

        except SQLAlchemyError:

            db.rollback()

            logger.exception(

                "Database error during email verification."

            )

            raise ValueError(

                "Unable to verify email."

            )

        except Exception:

            db.rollback()

            raise

    # ==========================================================
    # Login
    # ==========================================================

    @staticmethod
    def login_user(
        db: Session,
        email: str,
        password: str,
    ):             
        # ==================================================
        # Normalize Email
        # ==================================================

        email = AuthService._normalize_email(
            email
        )

        try:

            # ==================================================
            # Find User
            # ==================================================

            user = (

                db.query(User)

                .filter(

                    User.email == email

                )

                .first()

            )

            # ==================================================
            # Invalid Credentials
            # ==================================================

            if user is None:

                logger.warning(

                    "Login failed for email: %s",

                    email,

                )

                return None

            # ==================================================
            # Verify Password
            # ==================================================

            if not verify_password(

                password,

                user.password,

            ):

                logger.warning(

                    "Invalid password for user: %s",

                    user.email,

                )

                return None

            # ==================================================
            # Verify Email
            # ==================================================

            if not user.is_active:

                raise ValueError(

                    "Please verify your email before logging in."

                )

            # ==================================================
            # Generate JWT Token
            # ==================================================

            access_token = create_access_token(

                {

                    "sub": user.email,

                    "user_id": user.id,

                    "role": user.role,

                }

            )

            logger.info(

                "User logged in successfully: %s",

                user.email,

            )

            # ==================================================
            # Return Login Response
            # ==================================================

            return {

                "access_token": access_token,

                "token_type": "bearer",

            }

        except SQLAlchemyError:

            logger.exception(

                "Database error during login."

            )

            raise ValueError(

                "Unable to login."

            )

        except Exception:

            raise

    # ==========================================================
    # Forgot Password
    # ==========================================================

    @staticmethod
    async def forgot_password(
        db: Session,
        email: str,
    ):   
        # ==================================================
        # Normalize Email
        # ==================================================

        email = AuthService._normalize_email(
            email
        )

        try:

            # ==================================================
            # Find User
            # ==================================================

            user = (

                db.query(User)

                .filter(

                    User.email == email

                )

                .first()

            )

            # ==================================================
            # Security:
            # Never reveal whether email exists
            # ==================================================

            if user is None:

                logger.warning(

                    "Password reset requested for unknown email: %s",

                    email,

                )

                return {

                    "message":

                    "Password reset email sent successfully."

                }

            # ==================================================
            # Generate Secure Reset Token
            # ==================================================

            token = generate_reset_token()

            expire_time = (

                AuthService._reset_expiry()

            )

            user.reset_token = token

            user.reset_token_expires = expire_time

            db.commit()

            # ==================================================
            # Build Reset Link
            # ==================================================

            reset_link = (

                f"{settings.FRONTEND_URL}"

                f"/reset-password.html"

                f"?token={token}"

            )

            # ==================================================
            # Send Email
            # ==================================================

            await EmailService.send_password_reset_email(

                email=user.email,

                reset_link=reset_link,

            )

            logger.info(

                "Password reset email sent to %s",

                user.email,

            )

            return {

                "message":

                "Password reset email sent successfully."

            }

        except SQLAlchemyError:

            db.rollback()

            logger.exception(

                "Database error while generating password reset."

            )

            raise ValueError(

                "Unable to process password reset request."

            )

        except Exception:

            db.rollback()

            raise

    # ==========================================================
    # Reset Password
    # ==========================================================

    @staticmethod
    def reset_password(
        db: Session,
        token: str,
        new_password: str,
    ):   
        # ==================================================
        # Validate Password
        # ==================================================

        AuthService._validate_password(
            new_password
        )

        try:

            # ==================================================
            # Find User
            # ==================================================

            user = (

                db.query(User)

                .filter(

                    User.reset_token == token

                )

                .first()

            )

            if user is None:

                raise ValueError(

                    "Invalid reset token."

                )

            # ==================================================
            # Validate Expiry
            # ==================================================

            expires = user.reset_token_expires

            if expires is None:

                raise ValueError(

                    "Reset link has expired."

                )

            # Timezone-safe comparison

            if expires.tzinfo is not None:

                expires = expires.replace(

                    tzinfo=None

                )

            if expires < AuthService._utc_now():

                raise ValueError(

                    "Reset link has expired."

                )

            # ==================================================
            # Prevent Password Reuse
            # ==================================================

            if verify_password(

                new_password,

                user.password,

            ):

                raise ValueError(

                    "New password cannot be the same as your current password."

                )

            # ==================================================
            # Update Password
            # ==================================================

            user.password = hash_password(

                new_password

            )

            # ==================================================
            # Remove Reset Token
            # ==================================================

            user.reset_token = None

            user.reset_token_expires = None

            db.commit()

            logger.info(

                "Password reset completed for %s",

                user.email,

            )

            return {

                "message":

                "Password reset successfully."

            }

        except SQLAlchemyError:

            db.rollback()

            logger.exception(

                "Database error during password reset."

            )

            raise ValueError(

                "Unable to reset password."

            )

        except Exception:

            db.rollback()

            raise

    # ==========================================================
    # Resend Verification Email
    # ==========================================================

    @staticmethod
    async def resend_verification_email(
        db: Session,
        email: str,
    ):      
        # ==================================================
        # Normalize Email
        # ==================================================

        email = AuthService._normalize_email(
            email
        )

        try:

            # ==================================================
            # Find User
            # ==================================================

            user = (

                db.query(User)

                .filter(

                    User.email == email

                )

                .first()

            )

            # ==================================================
            # Security
            # Never reveal whether account exists
            # ==================================================

            if user is None:

                logger.warning(

                    "Verification email requested for unknown email: %s",

                    email,

                )

                return {

                    "message":

                    "If the account exists, a verification email has been sent."

                }

            # ==================================================
            # Already Verified
            # ==================================================

            if user.is_active:

                return {

                    "message":

                    "Email is already verified."

                }

            # ==================================================
            # Generate Verification Token
            # ==================================================

            verification_token = generate_reset_token()

            verification_expire = (

                AuthService._verification_expiry()

            )

            user.verification_token = verification_token

            user.verification_token_expires = verification_expire

            db.commit()

            # ==================================================
            # Generate Verification Link
            # ==================================================

            verification_link = (

                f"{settings.FRONTEND_URL}"

                f"/verify-email.html"

                f"?token={verification_token}"

            )

            # ==================================================
            # Send Verification Email
            # ==================================================

            await EmailService.send_verification_email(

                email=user.email,

                verification_link=verification_link,

            )

            logger.info(

                "Verification email resent to %s",

                user.email,

            )

            return {

                "message":

                "Verification email sent successfully."

            }

        except SQLAlchemyError:

            db.rollback()

            logger.exception(

                "Database error while resending verification email."

            )

            raise ValueError(

                "Unable to resend verification email."

            )

        except Exception:

            db.rollback()

            raise                    