from fastapi import Depends
from fastapi import HTTPException
from fastapi.security import OAuth2PasswordBearer

from jose import JWTError

from sqlalchemy.orm import Session

from app.database.session import SessionLocal
from app.database.models import User

from app.core.security import verify_access_token


# =====================================
# Database Dependency
# =====================================

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# =====================================
# JWT Dependency
# =====================================

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/v1/auth/login"
)


# =====================================
# Current Logged-in User
# =====================================

def get_current_user(

    token: str = Depends(oauth2_scheme),

    db: Session = Depends(get_db),

):

    credentials_exception = HTTPException(

        status_code=401,

        detail="Could not validate credentials",

        headers={
            "WWW-Authenticate": "Bearer"
        },

    )

    try:

        payload = verify_access_token(token)

        if payload is None:
            raise credentials_exception

        email = payload.get("sub")

        if email is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if user is None:
        raise credentials_exception

    return user