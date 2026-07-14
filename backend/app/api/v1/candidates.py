from fastapi import APIRouter

router = APIRouter(
    prefix="/candidates",
    tags=["Candidates"]
)


@router.get("/")
def candidates_home():
    return {
        "message": "Candidates Route"
    }