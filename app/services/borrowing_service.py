
from datetime import date, timedelta

from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.borrowing import Borrowing
from app.schemas.borrowing_schema import BorrowingCreate, BorrowingReturn

from app.repositories import borrowing_repositories
from app.repositories import book_repositories
from app.repositories import member_repositories


# BORROW BOOK
def borrow_book(db: Session, borrowing: BorrowingCreate):

    book = book_repositories.get_book_by_id(db, borrowing.book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    member = member_repositories.get_member_by_id(db, borrowing.member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    if book.available_copies <= 0:
        raise HTTPException(status_code=400, detail="Book is not available")
    
    existing_borrowing = borrowing_repositories.get_active_borrowing(db, borrowing.book_id, borrowing.member_id)
    if existing_borrowing:
        raise HTTPException(status_code=400, detail="Book is already borrowed")
    active_count = borrowing_repositories.count_active_borrowings(db, borrowing.member_id)

    if active_count >= 3:
        raise HTTPException(status_code=400, detail="Maximum borrowing limit reached")
    borrow_date = date.today()
    due_date = borrow_date + timedelta(days=14)


    new_borrowing = Borrowing(book_id=borrowing.book_id,member_id=borrowing.member_id,borrow_date=borrow_date,due_date=due_date,late_fee=0,is_returned=False)
    book.available_copies -= 1
    borrowing_repositories.create_borrowing(db, new_borrowing)
    db.commit()
    db.refresh(new_borrowing)

    return new_borrowing


# RETURN BOOK
def return_book(db: Session, borrowing_id: int, return_data: BorrowingReturn):
    borrowing = borrowing_repositories.get_borrowing_by_id(db, borrowing_id)

    if not borrowing:
        raise HTTPException(status_code=404, detail="Borrowing not found")

    if borrowing.is_returned:
        raise HTTPException(status_code=400, detail="Book is already returned")

    book = book_repositories.get_book_by_id(db, borrowing.book_id)
    if not book:
        raise HTTPException(status_code=404, detail="Book not found")
    
    return_date = return_data.return_date
    if return_date is None:
        return_date = date.today()

    if return_date < borrowing.borrow_date:
        raise HTTPException(status_code=400, detail="Invalid return date")
    overdue_days = (return_date - borrowing.due_date).days

    late_fee = 0
    if overdue_days > 0:
        late_fee = overdue_days * 10

    borrowing_repositories.return_borrowing(db, borrowing, return_date, late_fee)
    book.available_copies += 1

    db.commit()
    db.refresh(borrowing)
    return borrowing


# GET ACTIVE BORROWINGS
def list_active_borrowings(db: Session, member_id: int):
    member = member_repositories.get_member_by_id(db, member_id)

    if not member:
        raise HTTPException(status_code=404, detail="Member not found")

    return borrowing_repositories.get_active_borrowings(db, member_id)


# GET BORROWING HISTORY
def get_borrowing_history(db: Session, member_id: int):
    member = member_repositories.get_member_by_id(db, member_id)

    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    return borrowing_repositories.get_borrowing_history(db, member_id)


# GET BORROWING BY ID
def get_borrowing(db: Session, borrowing_id: int):
    borrowing = borrowing_repositories.get_borrowing_by_id(db, borrowing_id)
    if not borrowing:
        raise HTTPException(status_code=404, detail="Borrowing not found")
    return borrowing
