from fastapi import APIRouter
from . import books_api


api_router = APIRouter(
    prefix="/books",
)

api_router.include_router(
    books_api.router,
    tags=["books"]
)