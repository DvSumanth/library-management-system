
from datetime import date

from sqlalchemy.orm import Session

from app.models.borrowing import Borrowing


# CREATE BORROWING
def create_borrowing(db: Session, borrowing: Borrowing):
    db.add(borrowing)
    return borrowing


# GET BORROWING BY ID
def get_borrowing_by_id(db: Session, borrowing_id: int):
    return db.query(Borrowing).filter(Borrowing.borrowing_id == borrowing_id).first()


# GET ACTIVE BORROWING FOR A BOOK AND MEMBER
def get_active_borrowing(db: Session, book_id: int, member_id: int):
    return db.query(Borrowing).filter(Borrowing.book_id == book_id,Borrowing.member_id == member_id,Borrowing.is_returned == False).first()


# COUNT ACTIVE BORROWINGS FOR A MEMBER
def count_active_borrowings(db: Session, member_id: int):
    return db.query(Borrowing).filter(Borrowing.member_id == member_id,Borrowing.is_returned == False).count()


# GET ACTIVE BORROWINGS FOR A MEMBER
def get_active_borrowings(db: Session, member_id: int):
    return db.query(Borrowing).filter(Borrowing.member_id == member_id,Borrowing.is_returned == False).all()


# GET COMPLETE BORROWING HISTORY FOR A MEMBER
def get_borrowing_history(db: Session, member_id: int):
    return db.query(Borrowing).filter(Borrowing.member_id == member_id).order_by(Borrowing.borrowing_id.desc()).all()


# RETURN BOOK
def return_borrowing(
    db: Session,borrowing: Borrowing,return_date: date,late_fee: int):
    borrowing.return_date = return_date
    borrowing.late_fee = late_fee
    borrowing.is_returned = True

    return borrowing
