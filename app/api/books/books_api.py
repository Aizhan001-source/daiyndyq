from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from api.books.books_schemas import BookRead
from data_access.db.session import get_db
from data_access.books.books_repository import BooksRepository
from business_logic.books.books_service import BooksService

router = APIRouter()

def get_users_service(db: AsyncSession = Depends(get_db)) -> BooksService:
    repo = BooksRepository(db)
    return BooksService(repo)

@router.get("/", response_model=list[BookRead])
async def get_books(service: BooksService = Depends(get_users_service)):
    return await service.get_books()

@router.get("/{book_id}", response_model=BookRead)
async def get_book(
    book_id: str,  
    service: BooksService = Depends(get_users_service)
):
    book = await service.get_book_by_id(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    return book