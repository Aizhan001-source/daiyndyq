from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from api.authors.authors_schemas import AuthorRead
from data_access.db.session import get_db
from data_access.authors.authors_repository import AuthorsRepository
from business_logic.authors.authors_service import AuthorsService

router = APIRouter()


def get_authors_service(db: AsyncSession = Depends(get_db)) -> AuthorsService:
    repo = AuthorsRepository(db)
    return AuthorsService(repo)


@router.get("/", response_model=list[AuthorRead])
async def get_authors(service: AuthorsService = Depends(get_authors_service)):
    return await service.get_authors()


@router.get("/{author_id}", response_model=AuthorRead)
async def get_author(author_id: str, service: AuthorsService = Depends(get_authors_service)):
    author = await service.get_author_by_id(author_id)
    if not author:
        raise HTTPException(status_code=404, detail="Author not found")
    return author