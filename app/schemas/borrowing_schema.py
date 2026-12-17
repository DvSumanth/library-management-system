
from datetime import date

from pydantic import BaseModel, Field, ConfigDict


class BorrowingCreate(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    book_id: int = Field(alias="bookId", gt=0)
    member_id: int = Field(alias="memberId", gt=0)


class BorrowingReturn(BaseModel):
    return_date: date | None = Field(default=None,alias="returnDate")


class BorrowingResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True,populate_by_name=True)

    borrowing_id: int = Field(alias="borrowingId")
    book_id: int = Field(alias="bookId")
    member_id: int = Field(alias="memberId")
    borrow_date: date = Field(alias="borrowDate")
    due_date: date = Field(alias="dueDate")
    return_date: date | None = Field(alias="returnDate")
    late_fee: int = Field(alias="lateFee")
    is_returned: bool = Field(alias="isReturned")
