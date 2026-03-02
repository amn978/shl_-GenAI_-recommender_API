from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Optional

router = APIRouter(prefix="/recommend", tags=["Recommendation"])

# ----------- Request Schema -----------
class RecommendRequest(BaseModel):
    query: str
    top_k: Optional[int] = 5
    use_rag: Optional[bool] = True
    use_hybrid: Optional[bool] = True

# ----------- Response Schema -----------
class RecommendResponse(BaseModel):
    query: str
    results: list
    strategy: str

# ----------- Endpoint -----------
@router.post("/", response_model=RecommendResponse)
def recommend(req: RecommendRequest):
    # Temporary mock logic
    return {
        "query": req.query,
        "results": [
            {"id": 1, "score": 0.91, "title": "Java Developer Assessment"},
            {"id": 2, "score": 0.87, "title": "Backend Developer Test"}
        ],
        "strategy": "hybrid-rag" if req.use_rag and req.use_hybrid else "basic"
    }