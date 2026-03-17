from fastapi import APIRouter
from api.authors.authors_api import router as authors_router
from api.books.books_api import router as books_router

api_router = APIRouter()

api_router.include_router(
    authors_router,
    prefix="/api/authors",
    tags=["Authors"]
)

api_router.include_router(
    books_router,
    prefix="/api/books",
    tags=["Books"]
)