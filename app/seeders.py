import asyncio
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from uuid import uuid4

from data_access.db.session import AsyncSessionLocal
from data_access.db.models.authors import Author
from data_access.db.models.books import Book


async def seed_authors(db: AsyncSession):
    authors_data = [
        {"name": "J.K. Rowling"},
        {"name": "George R.R. Martin"},
        {"name": "Tolkien"},
    ]

    for a in authors_data:
        result = await db.execute(select(Author).where(Author.name == a["name"]))
        exists = result.scalar_one_or_none()

        if not exists:
            db.add(Author(id=uuid4(), name=a["name"]))

    await db.commit()


async def seed_books(db: AsyncSession):
    # Получаем всех авторов
    result = await db.execute(select(Author))
    authors = result.scalars().all()

    books_data = [
        {"title": "Harry Potter", "price": "29.99", "author_name": "J.K. Rowling"},
        {"title": "Game of Thrones", "price": "39.99", "author_name": "George R.R. Martin"},
        {"title": "The Hobbit", "price": "24.99", "author_name": "Tolkien"},
    ]

    for b in books_data:
        result = await db.execute(select(Book).where(Book.title == b["title"]))
        exists = result.scalar_one_or_none()

        if not exists:
            # Находим автора по имени
            author = next((a for a in authors if a.name == b["author_name"]), None)
            if author:
                db.add(
                    Book(
                        id=uuid4(),
                        title=b["title"],
                        price=b["price"],  # оставляем String, как в модели
                        author_id=author.id
                    )
                )

    await db.commit()


async def run_seeders(db: AsyncSession):
    await seed_authors(db)
    await seed_books(db)


async def main():
    async with AsyncSessionLocal() as db:
        await run_seeders(db)
        print("Authors and Books seeded successfully!")


if __name__ == "__main__":
    asyncio.run(main())