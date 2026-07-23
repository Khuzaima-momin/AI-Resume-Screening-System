from app.database.base import Base
from app.database.connection import engine

# Import all models so SQLAlchemy registers them
from app.database import models


def create_tables():
    Base.metadata.create_all(bind=engine)