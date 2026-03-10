from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class ClickResponse(BaseModel):
    id: UUID
    user_id: UUID
    job_id: UUID
    clicked_at: datetime

    class Config:
        from_attributes = True
