import secrets

from datetime import datetime, timedelta, timezone

from sqlalchemy.orm import Session

from app.database.models import User
from app.core.config import settings
from app.core.security import hash_password


class PasswordResetService:

    @staticmethod
    def generate_reset_token():

        return secrets.token_urlsafe(32)

    @staticmethod
    def create_reset_request(
        db: Session,
        email: str,
    ):

        user = (
            db.query(User)
            .filter(User.email == email)
            .first()
        )

        if not user:
            return None

        token = PasswordResetService.generate_reset_token()

        expire = (
            datetime.now(timezone.utc)
            +
            timedelta(minutes=30)
        )

        user.reset_token = token

        user.reset_token_expires = expire

        db.commit()

        return token

    @staticmethod
    def verify_token(
        db: Session,
        token: str,
    ):

        user = (
            db.query(User)
            .filter(User.reset_token == token)
            .first()
        )

        if not user:
            return None

        if user.reset_token_expires is None:
            return None

        if user.reset_token_expires < datetime.now(timezone.utc):
            return None

        return user

    @staticmethod
    def reset_password(
        db: Session,
        token: str,
        password: str,
    ):

        user = PasswordResetService.verify_token(
            db,
            token,
        )

        if not user:
            return False

        user.password = hash_password(password)

        user.reset_token = None

        user.reset_token_expires = None

        db.commit()

        return True