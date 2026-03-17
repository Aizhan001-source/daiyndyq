from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from api.books.books_schemas import BookRead
from data_access.db.models.books import Book


class BooksRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> List[BookRead]:
        result = await self.db.execute(select(Book))
        books = result.scalars().all()

        return [
            BookRead(
                id=book.id,
                title=book.title,
                price=book.price,
                author_id=book.author_id
            )
            for book in books
        ]

    async def get_by_id(self, book_id: str) -> BookRead | None:
        result = await self.db.execute(
            select(Book).where(Book.id == book_id)
        )
        book = result.scalar_one_or_none()
        if not book:
            return None

        return BookRead(
            id=book.id,
            title=book.title,
            price=book.price,
            author_id=book.author_id
        )