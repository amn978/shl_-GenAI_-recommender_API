from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["Health"])

@router.get("/")
def health():
    return {
        "status": "ok",
        "service": "SHL GenAI Recommender",
        "version": "1.0.0"
    }