from data_access.authors.authors_repository import AuthorsRepository
# from data_access.db.models.authors import Author
# from api.authors.authors_schemas import AuthorRead

class AuthorsService:
    def __init__(self, repo: AuthorsRepository):
        self.repo = repo
    
    async def get_authors(self):
        return await self.repo.get_all()
    
    async def get_author_by_id(self, author_id: str):
        return await self.repo.get_by_id(author_id)