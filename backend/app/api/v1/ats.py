from fastapi import APIRouter

router = APIRouter(
    prefix="/ats",
    tags=["ATS Score"]
)


@router.get("/")
def ats_home():
    return {
        "message": "ATS Route"
    }