from uuid import UUID
from pydantic import BaseModel, ConfigDict, Field


class ClientCreate(BaseModel):
    name: str = Field(min_length=2, max_length=180)


class ClientRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: UUID
    firm_id: UUID
    name: str


class ClientMemberCreate(BaseModel):
    user_id: UUID
    role: str = Field(pattern="^(accountant|client_user)$")
