from fastapi import FastAPI
from app.api.routes import health, users, documents
from app.core.config import settings
from app.models import user, document, chunk  # noqa: F401 - ensure all models are registered with SQLAlchemy


app=FastAPI(title=settings.PROJECT_NAME)

app.include_router(
    health.router,
    prefix=settings.API_V1_PREFIX,
    tags=["Health"],
)
app.include_router(
    users.router,
    prefix=settings.API_V1_PREFIX,
    tags=["Users"],
)
app.include_router(
    documents.router,
    prefix=settings.API_V1_PREFIX,
    tags=["Documents"],
)
@app.get("/")
def root():
    return{
        "message":"Welcome to DealLens AI API",
    }