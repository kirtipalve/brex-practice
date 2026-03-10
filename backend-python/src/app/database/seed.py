from sqlalchemy.orm import Session

from ..seed import seed


def seed_database(db: Session) -> None:
    # Backward-compatible wrapper: canonical seeding is in app/seed.py
    del db
    seed()
