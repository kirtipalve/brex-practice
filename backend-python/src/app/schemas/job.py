from uuid import UUID

from pydantic import BaseModel


class JobResponse(BaseModel):
    id: UUID
    organization: str
    role: str
    industry: str
    description: str

    class Config:
        from_attributes = True
