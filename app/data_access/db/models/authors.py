from sqlalchemy import (Column, String, TIMESTAMP)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid
from sqlalchemy.sql import func
from data_access.db.base import Base

class Author(Base):
    __tablename__ = 'author'

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    name = Column(String(50), nullable=False)

    create_at = Column(TIMESTAMP,server_default=func.now())

    books = relationship("Book", back_populates="author")