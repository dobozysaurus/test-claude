from typing import Optional
from datetime import datetime
from pydantic import BaseModel


class Execution(BaseModel):
    id: Optional[int] = None
    name: str
    status: str
    description: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
