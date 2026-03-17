from typing import List
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from api.authors.authors_schemas import AuthorRead
from api.books.books_schemas import BookRead
from data_access.db.models.authors import Author


class AuthorsRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self) -> List[AuthorRead]:
        result = await self.db.execute(
            select(Author).options(selectinload(Author.books))
        )
        authors = result.scalars().all()

        return [
            AuthorRead(
                id=author.id,
                name=author.name,
                create_at=author.create_at,
                books=[
                    BookRead(
                        id=book.id,
                        title=book.title,
                        price=book.price,
                        author_id=book.author_id
                    )
                    for book in author.books
                ]
            )
            for author in authors
        ]

    async def get_by_id(self, author_id: str) -> AuthorRead | None:
        result = await self.db.execute(
            select(Author).options(selectinload(Author.books)).where(Author.id == author_id)
        )
        author = result.scalar_one_or_none()
        if not author:
            return None

        return AuthorRead(
            id=author.id,
            name=author.name,
            create_at=author.create_at,
            books=[
                BookRead(
                    id=book.id,
                    title=book.title,
                    price=book.price,
                    author_id=book.author_id
                )
                for book in author.books
            ]
        )