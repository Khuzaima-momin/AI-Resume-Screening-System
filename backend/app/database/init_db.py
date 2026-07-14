from app.database.base import Base
from app.database.connection import engine

# Import models so SQLAlchemy registers them
from app.database.models import (
    User,
    Job,
    Resume,
    Application,
    ATSResult,
)


def create_tables():
    Base.metadata.create_all(bind=engine)