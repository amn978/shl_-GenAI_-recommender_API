from fastapi import FastAPI
from genai_api.app.routes.health import router as health_router
from genai_api.app.routes.recommend import router as recommend_router

app = FastAPI(title="SHL GenAI Recommender API")

# Routers
app.include_router(health_router)
app.include_router(recommend_router)

# Root
@app.get("/")
def root():
    return {"status": "API working 🚀"}