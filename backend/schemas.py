from typing import Optional
from datetime import datetime
from pydantic import BaseModel


class ExecutionCreate(BaseModel):
    name: str
    status: str
    description: Optional[str] = None


class ExecutionUpdate(BaseModel):
    name: Optional[str] = None
    status: Optional[str] = None
    description: Optional[str] = None


class ExecutionResponse(BaseModel):
    id: int
    name: str
    status: str
    description: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
