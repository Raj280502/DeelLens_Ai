from datetime import datetime
from pydantic import BaseModel

class DocumentResponse(BaseModel):
    id: int
    file_name: str
    stored_file_path: str
    extracted_text: str | None
    owner_id: int
    created_at: datetime

    model_config = {
        "from_attributes": True,
    }