from pydantic import BaseModel
from typing import List

class RecommendRequest(BaseModel):
    skills: List[str]
    experience_years: int
    education: str
    interests: List[str]

class RecommendResponse(BaseModel):
    recommended_roles: List[str]
    confidence_score: float