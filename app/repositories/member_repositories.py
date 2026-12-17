
from sqlalchemy.orm import Session

from app.models.member import Member


# CREATE MEMBER
def create_member(db: Session, member: Member):
    db.add(member)
    return member


# GET MEMBER BY ID
def get_member_by_id(db: Session, member_id: int):
    return db.query(Member).filter(Member.member_id == member_id).first()


# GET ALL MEMBERS
def get_all_members(db: Session):
    return db.query(Member).all()


# GET MEMBER BY EMAIL
def get_member_by_email(db: Session, email: str):
    return db.query(Member).filter(Member.email == email).first()
