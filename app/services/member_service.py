
from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.member import Member
from app.schemas.member_schema import MemberCreate
from app.repositories import member_repositories


# REGISTER MEMBER
def add_member(db: Session, member: MemberCreate):

    existing_member = member_repositories.get_member_by_email(db, member.email)
    if existing_member:
        raise HTTPException(status_code=409,detail="Email already exists")
    new_member = Member(member_id=member.member_id,name=member.name,email=member.email)
    member_repositories.create_member(db, new_member)

    db.commit()
    db.refresh(new_member)
    return new_member


# GET ALL MEMBERS
def list_members(db: Session):
    return member_repositories.get_all_members(db)


# GET MEMBER BY ID
def get_member(db: Session, member_id: int):
    member = member_repositories.get_member_by_id(db, member_id)
    if not member:
        raise HTTPException(status_code=404, detail="Member not found")
    return member
