import logging
from pkg.config.mogodb import get_mongoDb
from pkg.service.book_service import BookService
from pkg.repository.book_repo import BookRepository
from pkg.dto.book_dto import BookDto, InsertBook, UpdateBook
from fastapi import APIRouter, Depends, HTTPException, status


router = APIRouter(prefix= '/api/internal/books', tags=['Books'])


@router.get("/books") 
async def get_all_books():
   
    pass

@router.post("/books")
async def create_book(book_data: InsertBook):
    pass

def get_book_service() -> BookService:
    return BookService(BookRepository(get_mongoDb()))

@router.post('/v1', response_model=BookDto, status_code=status.HTTP_201_CREATED)
def create_book(book: InsertBook, service: BookService = Depends(get_book_service)):   
    return service.create_book(book)


@router.get('/author/v1', tags=["TO-DO"], summary="Find books by author")
def get_by_author(author: str, service: BookService = Depends(get_book_service)):
    logging.warning(f"GET /author/v1 - Not implemented (author: {author})")
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get('/genre/v1', tags=["TO-DO"], summary="Find book by genre")
def get_by_genre(genre: str, service: BookService = Depends(get_book_service)):
    logging.warning(f"GET /genre/v1 - Not implemented (genre: {genre})")
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get('/quote/v1', tags=["TO-DO"], summary="Find book by quotes")
def get_quotes(text_serch: str, service: BookService = Depends(get_book_service)):
    logging.warning(f"GET /quote/v1 - Not implemented (search: {text_serch})")
    raise HTTPException(status_code=501, detail="Not implemented yet")


@router.get('/isbn/v1', response_model=BookDto)
def get_by_isbn(isbn: str, service: BookService = Depends(get_book_service)):
    return service.get_book_by_isbn(isbn)


@router.get('/{book_id}/v1', response_model=BookDto)
def get_by_Id(book_id: str, service: BookService = Depends(get_book_service)):
    return service.get_book_by_Id(book_id)


@router.patch('/{update_id}/v1', response_model=BookDto)
def update_book(update_id: str, book: UpdateBook, service: BookService = Depends(get_book_service)):
    return service.update_book_by_Id(update_id, book)


@router.delete('/{id}/v1')
def delete_book(id: str, service: BookService = Depends(get_book_service)):
    return service.delete_book_by_Id(id)

