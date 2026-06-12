from datetime import datetime 
from pydantic import BaseModel,EmailStr 

class UserCreate(BaseModel):
    email:EmailStr
    full_name:str | None=None
    password:str

class UserResponse(BaseModel):
    id:int
    email:EmailStr
    full_name:str |None
    is_active:bool
    created_at:datetime

    model_config={
        "from_attributes":True,
    }