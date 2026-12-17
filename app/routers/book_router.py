
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.book_schema import BookCreate, BookResponse
from app.services import book_service


router = APIRouter(prefix="/books",tags=["Books"])


# creating BOOK
@router.post("/", response_model=BookResponse, status_code=201)
def add_book(book: BookCreate, db: Session = Depends(get_db)):
    return book_service.add_book(db, book)


# GET ALL BOOKS
@router.get("/", response_model=list[BookResponse])
def list_books(db: Session = Depends(get_db)):
    return book_service.list_books(db)


# SEARCH BOOKS BY TITLE OR AUTHOR
@router.get("/search", response_model=list[BookResponse])
def search_books(search_text: str, db: Session = Depends(get_db)):
    return book_service.search_books(db, search_text)


# GET BOOK BY ID
@router.get("/{book_id}", response_model=BookResponse)
def get_book(book_id: int, db: Session = Depends(get_db)):
    return book_service.get_book(db, book_id)
