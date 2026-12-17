from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field


class FirmCreate(BaseModel):
    name: str = Field(min_length=2, max_length=180)


class FirmRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    name: str


class FirmMembershipRead(BaseModel):
    firm: FirmRead
    role: str

from pydantic import EmailStr

class FirmMemberCreate(BaseModel):
    email: EmailStr
    role: str = Field(pattern="^(admin|accountant)$")
