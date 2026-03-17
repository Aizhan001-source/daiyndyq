from data_access.books.books_repository import BooksRepository

class BooksService:
    def __init__(self, repo: BooksRepository):
        self.repo = repo
    
    async def get_books(self):
        return await self.repo.get_all()
    
    async def get_book_by_id(self, book_id: str):
        return await self.repo.get_by_id(book_id)