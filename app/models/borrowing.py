
from sqlalchemy import Column, Integer, Date, Boolean, ForeignKey, CheckConstraint
from sqlalchemy.orm import relationship

from app.database import Base


class Borrowing(Base):
    __tablename__ = "borrowings"

    borrowing_id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.book_id", ondelete="RESTRICT"), nullable=False)
    member_id = Column(Integer, ForeignKey("members.member_id", ondelete="RESTRICT"), nullable=False)
    borrow_date = Column(Date, nullable=False)
    due_date = Column(Date, nullable=False)
    return_date = Column(Date, nullable=True)
    late_fee = Column(Integer, nullable=False, default=0)
    is_returned = Column(Boolean, nullable=False, default=False)

    book = relationship("Book", back_populates="borrowings")
    member = relationship("Member", back_populates="borrowings")

    __table_args__ = (
        CheckConstraint("due_date >= borrow_date", name="check_due_date"),
        CheckConstraint("return_date IS NULL OR return_date >= borrow_date", name="check_return_date"),
        CheckConstraint("late_fee >= 0", name="check_late_fee_nonnegative"),
        CheckConstraint(
            "(is_returned = FALSE AND return_date IS NULL) OR "
            "(is_returned = TRUE AND return_date IS NOT NULL)",
            name="check_return_status"
        ),
    )
