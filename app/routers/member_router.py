
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.member_schema import MemberCreate, MemberResponse
from app.services import member_service


router = APIRouter(prefix="/members",tags=["Members"])


# REGISTER MEMBER
@router.post("/", response_model=MemberResponse, status_code=201)
def add_member(member: MemberCreate, db: Session = Depends(get_db)):
    return member_service.add_member(db, member)


# GET ALL MEMBERS
@router.get("/", response_model=list[MemberResponse])
def list_members(db: Session = Depends(get_db)):
    return member_service.list_members(db)


# GET MEMBER BY ID
@router.get("/{member_id}", response_model=MemberResponse)
def get_member(member_id: int, db: Session = Depends(get_db)):
    return member_service.get_member(db, member_id)
