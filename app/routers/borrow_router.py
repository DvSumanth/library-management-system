
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.borrowing_schema import (BorrowingCreate,BorrowingReturn,BorrowingResponse)

from app.services import borrowing_service
router = APIRouter(prefix="/borrowings",tags=["Borrowings"])


# BORROW BOOK
@router.post("/", response_model=BorrowingResponse, status_code=201)
def borrow_book(borrowing: BorrowingCreate,db: Session = Depends(get_db)):
    return borrowing_service.borrow_book(db, borrowing)


# RETURN BOOK
@router.put("/{borrowing_id}/return", response_model=BorrowingResponse)
def return_book(borrowing_id: int,return_data: BorrowingReturn,db: Session = Depends(get_db)):
    return borrowing_service.return_book(db, borrowing_id, return_data)


# GET ACTIVE BORROWINGS FOR A MEMBER
@router.get("/member/{member_id}/active", response_model=list[BorrowingResponse])
def list_active_borrowings(member_id: int,db: Session = Depends(get_db)):
    return borrowing_service.list_active_borrowings(db, member_id)


# GET COMPLETE BORROWING HISTORY FOR A MEMBER
@router.get("/member/{member_id}/history", response_model=list[BorrowingResponse])
def get_borrowing_history(member_id: int,db: Session = Depends(get_db)):
    return borrowing_service.get_borrowing_history(db, member_id)


# GET BORROWING BY ID
@router.get("/{borrowing_id}", response_model=BorrowingResponse)
def get_borrowing(borrowing_id: int,db: Session = Depends(get_db)):
    return borrowing_service.get_borrowing(db, borrowing_id)
