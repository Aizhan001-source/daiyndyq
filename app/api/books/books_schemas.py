from pydantic import BaseModel
from uuid import UUID
from typing import Optional

class BookRead(BaseModel):
    id: UUID
    title: str
    price: float
    author_id: UUID 

    class Config:
        from_attributes = True