import logging
import secrets
from datetime import (
    datetime,
    timedelta,
    timezone,
)
from typing import Any, Dict, Optional

from jose import (
    JWTError,
    jwt,
)
from passlib.context import CryptContext

from app.core.config import settings


# ==========================================================
# Logging
# ==========================================================

logger = logging.getLogger(__name__)


# ==========================================================
# Password Hashing Configuration
# ==========================================================

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
)


# ==========================================================
# Security Constants
# ==========================================================

ACCESS_TOKEN_EXPIRE_MINUTES = (
    settings.ACCESS_TOKEN_EXPIRE_MINUTES
)

SECRET_KEY = settings.SECRET_KEY

ALGORITHM = settings.ALGORITHM

RESET_TOKEN_LENGTH = 32


# ==========================================================
# Password Hashing
# ==========================================================

def hash_password(
    password: str,
) -> str:
    """
    Hash a plain-text password using bcrypt.

    Args:
        password: Plain-text password.

    Returns:
        Secure hashed password.
    """

    return pwd_context.hash(password)


# ==========================================================
# Password Verification
# ==========================================================

def verify_password(
    plain_password: str,
    hashed_password: str,
) -> bool:
    """
    Verify a password against its hash.

    Args:
        plain_password: User password.
        hashed_password: Stored bcrypt hash.

    Returns:
        True if password matches.
    """

    return pwd_context.verify(
        plain_password,
        hashed_password,
    )
# ==========================================================
# Create JWT Access Token
# ==========================================================

def create_access_token(
    data: Dict[str, Any],
    expires_delta: Optional[timedelta] = None,
) -> str:
    """
    Create a signed JWT access token.

    Args:
        data:
            Payload to encode.

        expires_delta:
            Optional custom expiration time.

    Returns:
        Encoded JWT token.
    """

    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + (
        expires_delta
        if expires_delta
        else timedelta(
            minutes=ACCESS_TOKEN_EXPIRE_MINUTES
        )
    )

    to_encode.update(
        {
            "exp": expire,
            "iat": datetime.now(timezone.utc),
        }
    )

    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )

    logger.info(
        "Access token created successfully."
    )

    return token


# ==========================================================
# Create Refresh Token
# ==========================================================

def create_refresh_token() -> str:
    """
    Generate a secure refresh token.

    Returns:
        Random URL-safe refresh token.
    """

    return secrets.token_urlsafe(64)
# ==========================================================
# Verify JWT Access Token
# ==========================================================

def verify_access_token(
    token: str,
) -> Optional[Dict[str, Any]]:
    """
    Verify and decode a JWT access token.

    Args:
        token:
            JWT token.

    Returns:
        Decoded payload if valid, otherwise None.
    """

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
        )

        logger.debug(
            "Access token verified successfully."
        )

        return payload

    except JWTError as exc:

        logger.warning(
            "Invalid JWT token: %s",
            str(exc),
        )

        return None


# ==========================================================
# Decode JWT (Raises Exception)
# ==========================================================

def decode_token(
    token: str,
) -> Dict[str, Any]:
    """
    Decode a JWT token.

    Unlike verify_access_token(), this function
    raises JWTError when the token is invalid.

    Args:
        token:
            JWT token.

    Returns:
        Decoded payload.
    """

    return jwt.decode(
        token,
        SECRET_KEY,
        algorithms=[ALGORITHM],
    )
# ==========================================================
# Generate Password Reset Token
# ==========================================================

def generate_reset_token() -> str:
    """
    Generate a secure password reset token.

    Returns:
        URL-safe random token.
    """

    token = secrets.token_urlsafe(
        RESET_TOKEN_LENGTH
    )

    logger.info(
        "Password reset token generated."
    )

    return token


# ==========================================================
# Password Strength Validation
# ==========================================================

def validate_password_strength(
    password: str,
) -> bool:
    """
    Validate password strength.

    Rules
    -----
    • Minimum 8 characters
    • One uppercase letter
    • One lowercase letter
    • One digit

    Returns:
        True if valid.
    """

    if len(password) < 8:
        return False

    if not any(c.isupper() for c in password):
        return False

    if not any(c.islower() for c in password):
        return False

    if not any(c.isdigit() for c in password):
        return False

    return True


# ==========================================================
# Token Expiration Helper
# ==========================================================

def get_token_expiration() -> datetime:
    """
    Return the default access token expiration time.

    Returns:
        UTC expiration datetime.
    """

    return datetime.now(
        timezone.utc
    ) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )


# ==========================================================
# Security Health Check
# ==========================================================

def security_health() -> dict:
    """
    Returns security configuration information.

    Useful for debugging and health endpoints.

    Returns:
        Dictionary containing security settings.
    """

    return {
        "algorithm": ALGORITHM,
        "access_token_expire_minutes": ACCESS_TOKEN_EXPIRE_MINUTES,
        "password_hashing": "bcrypt",
        "status": "healthy",
    }