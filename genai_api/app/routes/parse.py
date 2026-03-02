from fastapi import APIRouter
from app.services.llm import parse_query_with_llm

router = APIRouter()

@router.post("/parse")
def parse_job(data: dict):
    return parse_query_with_llm(data["text"])