
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException

from app.models.book import Book
from app.schemas.book_schema import BookCreate
from app.repositories import book_repositories


# CREATE BOOK
def add_book(db: Session, book: BookCreate):
    existing_book = book_repositories.get_book_by_id(db, book.book_id)

    if existing_book:
        raise HTTPException(status_code=400, detail="Book ID already exists")

    new_book = Book(
        book_id=book.book_id,
        title=book.title,
        author=book.author,
        isbn=book.isbn,
        total_copies=book.total_copies,
        available_copies=book.total_copies
    )

    try:
        book_repositories.create_book(db, new_book)
        db.commit()
        db.refresh(new_book)

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="ISBN already exists")

    return new_book


# GET ALL BOOKS
def list_books(db: Session):
    return book_repositories.get_all_books(db)


# SEARCH BOOKS
def search_books(db: Session, search_text: str):
    return book_repositories.search_books(db, search_text)


# GET BOOK BY ID
def get_book(db: Session, book_id: int):
    book = book_repositories.get_book_by_id(db, book_id)

    if not book:
        raise HTTPException(status_code=404, detail="Book not found")

    return book
