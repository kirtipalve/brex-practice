from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ...database.session import get_db
from ...models.job import Job
from ...models.user import User
from ...models.user_job_click import UserJobClick
from ...schemas.click import ClickResponse
from ..dependencies.auth import get_current_user

router = APIRouter(tags=["clicks"])


@router.post("/jobs/{job_id}/click", response_model=ClickResponse)
def record_job_click(
    job_id: UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    job = db.query(Job).filter(Job.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    click = UserJobClick(user_id=current_user.id, job_id=job.id)
    db.add(click)
    db.commit()
    db.refresh(click)
    return click
