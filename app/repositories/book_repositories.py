
from sqlalchemy.orm import Session

from app.models.book import Book


# CREATE BOOK
def create_book(db: Session, book: Book):
    db.add(book)
    return book


# GET BOOK BY ID
def get_book_by_id(db: Session, book_id: int):
    return db.query(Book).filter( Book.book_id == book_id).first()


# GET ALL BOOKS
def get_all_books(db: Session):
    return db.query(Book).all()


# SEARCH BOOKS BY TITLE OR AUTHOR
def search_books(db: Session, search_text: str):
    return db.query(Book).filter((Book.title.ilike(f"%{search_text}%")) |(Book.author.ilike(f"%{search_text}%"))).all()
