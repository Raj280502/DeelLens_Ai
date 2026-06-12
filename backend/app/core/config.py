from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME:str="DealLens AI"
    API_V1_PREFIX:str="/api/v1"
    
    DATABASE_URL:str="postgresql+psycopg://postgres:postgres@localhost:5432/deallens_ai"
    UPLOAD_DIR:str="uploads"

settings=Settings()