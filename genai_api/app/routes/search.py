from fastapi import APIRouter
from app.services.vector import VectorStore
from app.services.hybrid import hybrid_retrieval

router = APIRouter()
store = VectorStore()

@router.post("/build")
def build_index(data: dict):
    store.build(data["texts"])
    return {"status": "index built"}

@router.post("/search")
def search(data: dict):
    results = store.search(data["query"])
    return results