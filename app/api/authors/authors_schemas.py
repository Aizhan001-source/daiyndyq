from pydantic import BaseModel
from uuid import UUID
from typing import List, Optional
from api.books.books_schemas import BookRead
from datetime import datetime

class AuthorRead(BaseModel):
    id: UUID
    name: str
    create_at: datetime
    books: Optional[List[BookRead]] = []  

    class Config:
        from_attributes = True