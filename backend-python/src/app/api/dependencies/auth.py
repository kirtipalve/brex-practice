from typing import Optional
from uuid import UUID

from fastapi import Depends, Header, HTTPException
from sqlalchemy.orm import Session

from ...database.session import get_db
from ...models.user import User


def get_current_user(
    db: Session = Depends(get_db), x_user_id: Optional[str] = Header(default=None)
) -> User:
    if x_user_id:
        try:
            user_id = UUID(x_user_id)
        except ValueError as exc:
            raise HTTPException(status_code=400, detail="Invalid X-User-Id header") from exc

        user = db.query(User).filter(User.id == user_id).first()
        if not user:
            raise HTTPException(status_code=401, detail="User not found")
        return user

    # Interview playground fallback: use the first available user.
    user = db.query(User).order_by(User.created_at.asc()).first()
    if not user:
        raise HTTPException(status_code=401, detail="No users available")
    return user
