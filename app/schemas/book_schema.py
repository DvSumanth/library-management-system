
from pydantic import BaseModel, Field, ConfigDict


class BookCreate(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    book_id: int = Field(alias="bookId", gt=0)
    title: str = Field(min_length=1, max_length=255)
    author: str = Field(min_length=1, max_length=255)
    isbn: str = Field(min_length=10, max_length=20)
    total_copies: int = Field(alias="totalCopies", ge=1)


class BookResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    book_id: int = Field(alias="bookId")
    title: str
    author: str
    isbn: str
    total_copies: int = Field(alias="totalCopies")
    available_copies: int = Field(alias="availableCopies")
