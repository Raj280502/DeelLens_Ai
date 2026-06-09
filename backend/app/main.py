from fastapi import FastAPI 
from app.api.routes import health
from app.core.config import settings


app=FastAPI(title=settings.PROJECT_NAME)

app.include_router(
    health.router,
    prefix=settings.API_V1_PREFIX,
    tags=["Health"],
)

@app.get("/")
def root():
    return{
        "message":"Welcome to DealLens AI API",
    }