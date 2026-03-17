from fastapi import APIRouter
from . import authors_api


api_router = APIRouter(
    prefix="/authors",
)

api_router.include_router(
    authors_api.router,
    tags=["authors"]
)