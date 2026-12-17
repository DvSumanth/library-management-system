
from pydantic import BaseModel, Field, EmailStr, ConfigDict


class MemberCreate(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    member_id: int = Field(alias="memberId", gt=0)
    name: str = Field(min_length=1, max_length=255)
    email: EmailStr


class MemberResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True,populate_by_name=True)

    member_id: int = Field(alias="memberId")
    name: str
    email: EmailStr
