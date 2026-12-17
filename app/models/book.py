
from sqlalchemy import Column, Integer, String, CheckConstraint
from sqlalchemy.orm import relationship

from app.database import Base


class Book(Base):
    __tablename__ = "books"

    book_id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False, index=True)
    author = Column(String(255), nullable=False, index=True)
    isbn = Column(String(20), unique=True, nullable=False, index=True)
    total_copies = Column(Integer, nullable=False)
    available_copies = Column(Integer, nullable=False)

    borrowings = relationship("Borrowing", back_populates="book")

    __table_args__ = (
        CheckConstraint("total_copies >= 1", name="check_total_copies_positive"),
        CheckConstraint("available_copies >= 0", name="check_available_copies_nonnegative"),
        CheckConstraint("available_copies <= total_copies", name="check_available_not_exceed_total"),
    )
