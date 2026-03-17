from sqlalchemy import Column, String, TIMESTAMP, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from sqlalchemy.sql import func
from data_access.db.base import Base

class Book(Base):
    __tablename__ = 'books'

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    title = Column(String(225), nullable=False, unique=True)
    author_id = Column(UUID(as_uuid=True), ForeignKey("author.id"))
    price = Column(String(225), nullable=False)
    created_at = Column(TIMESTAMP, server_default=func.now())

    author = relationship("Author", back_populates="books")