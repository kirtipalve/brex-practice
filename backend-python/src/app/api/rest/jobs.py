from collections import Counter
from typing import List

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ...database.session import get_db
from ...models.job import Job
from ...models.user import User
from ...models.user_job_click import UserJobClick
from ...schemas.job import JobResponse
from ..dependencies.auth import get_current_user

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("/recommendations", response_model=List[JobResponse])
def get_recommendations(
    db: Session = Depends(get_db), current_user: User = Depends(get_current_user)
):
    clicked_job_ids = [
        row[0]
        for row in db.query(UserJobClick.job_id)
        .filter(UserJobClick.user_id == current_user.id)
        .all()
    ]

    role_to_match = current_user.desired_role
    if clicked_job_ids:
        clicked_roles = [
            row[0] for row in db.query(Job.role).filter(Job.id.in_(clicked_job_ids)).all()
        ]
        if clicked_roles:
            role_to_match = Counter(clicked_roles).most_common(1)[0][0]

    if not role_to_match:
        return []

    query = db.query(Job).filter(Job.role == role_to_match)
    if clicked_job_ids:
        query = query.filter(~Job.id.in_(clicked_job_ids))

    return query.all()
