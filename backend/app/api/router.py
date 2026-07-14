from fastapi import APIRouter

from app.api.v1.health import router as health_router
from app.api.v1.auth import router as auth_router
from app.api.v1.resume import router as resume_router
from app.api.v1.jobs import router as jobs_router
from app.api.v1.candidates import router as candidates_router
from app.api.v1.ats import router as ats_router
from app.api.v1.analytics import router as analytics_router

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(health_router)
api_router.include_router(auth_router)
api_router.include_router(resume_router)
api_router.include_router(jobs_router)
api_router.include_router(candidates_router)
api_router.include_router(ats_router)
api_router.include_router(analytics_router)