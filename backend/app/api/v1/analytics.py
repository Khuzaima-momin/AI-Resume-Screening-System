from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.dependencies import (
    get_db,
    get_current_user,
)

from app.database.models import User

from app.services.analytics_service import AnalyticsService


router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"],
)


@router.get(
    "/dashboard",
    summary="Recruiter Dashboard Analytics",
)
def dashboard(

    db: Session = Depends(get_db),

    current_user: User = Depends(get_current_user),

):

    return AnalyticsService.get_dashboard(

        db=db,

        current_user=current_user,

    )