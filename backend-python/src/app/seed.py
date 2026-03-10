from __future__ import annotations

from datetime import datetime, timedelta
from pathlib import Path
import sys

if __package__ is None or __package__ == "":
    # Allow running as: python src/app/seed.py
    sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.core.security import hash_password
from app.database.session import SessionLocal, engine
from app.models.base import Base
from app.models.job import Job
from app.models.user import User
from app.models.user_job_click import UserJobClick


def seed() -> None:
    db = SessionLocal()
    try:
        # Ensure tables exist when running this as a standalone script.
        Base.metadata.create_all(bind=engine)

        # Idempotent guard: if users already exist, skip all seeding.
        if db.query(User).first() is not None:
            print("Seed skipped: users already exist.")
            return

        now = datetime.utcnow()

        alice = User(
            user_name="alice",
            email="alice@test.com",
            hashed_password=hash_password("test123"),
            desired_role="Software Engineer",
            desired_industry="Fintech",
        )
        bob = User(
            user_name="bob",
            email="bob@test.com",
            hashed_password=hash_password("test123"),
            desired_role="Data Scientist",
            desired_industry="Healthcare",
        )
        db.add_all([alice, bob])
        db.flush()

        jobs = [
            Job(
                organization="Stripe",
                role="Software Engineer",
                industry="Fintech",
                description=(
                    "Build scalable ledger and payout services powering global money movement."
                ),
                created_at=now - timedelta(days=10),
            ),
            Job(
                organization="Brex",
                role="Software Engineer",
                industry="Fintech",
                description=(
                    "Develop card authorization and risk APIs to improve payment reliability."
                ),
                created_at=now - timedelta(days=9),
            ),
            Job(
                organization="Chime",
                role="Software Engineer",
                industry="Fintech",
                description=(
                    "Own backend systems for account funding, transfers, and transaction posting."
                ),
                created_at=now - timedelta(days=8),
            ),
            Job(
                organization="Google",
                role="Data Scientist",
                industry="Technology",
                description=(
                    "Design experimentation frameworks and analyze product adoption metrics."
                ),
                created_at=now - timedelta(days=7),
            ),
            Job(
                organization="Pfizer",
                role="Data Scientist",
                industry="Healthcare",
                description=(
                    "Build predictive models for clinical trial enrollment and patient retention."
                ),
                created_at=now - timedelta(days=6),
            ),
            Job(
                organization="Amazon",
                role="Product Manager",
                industry="E-commerce",
                description=(
                    "Lead roadmap for checkout conversion and post-purchase customer experience."
                ),
                created_at=now - timedelta(days=5),
            ),
            Job(
                organization="Airbnb",
                role="Machine Learning Engineer",
                industry="Travel",
                description=(
                    "Productionize ranking models for search relevance and booking conversion."
                ),
                created_at=now - timedelta(days=4),
            ),
            Job(
                organization="Uber",
                role="Backend Engineer",
                industry="Mobility",
                description=(
                    "Implement dispatch and pricing services with strict latency requirements."
                ),
                created_at=now - timedelta(days=3),
            ),
            Job(
                organization="NVIDIA",
                role="Data Engineer",
                industry="Semiconductors",
                description=(
                    "Build ETL pipelines for GPU telemetry and manufacturing quality analytics."
                ),
                created_at=now - timedelta(days=2),
            ),
            Job(
                organization="Mayo Clinic",
                role="Analytics Engineer",
                industry="Healthcare",
                description=(
                    "Model clinical and operational datasets to support patient-care dashboards."
                ),
                created_at=now - timedelta(days=1),
            ),
        ]
        db.add_all(jobs)
        db.flush()

        software_engineer_jobs = [job for job in jobs if job.role == "Software Engineer"]
        clicks = [
            UserJobClick(
                user_id=alice.id,
                job_id=software_engineer_jobs[0].id,
                clicked_at=now - timedelta(hours=36),
            ),
            UserJobClick(
                user_id=alice.id,
                job_id=software_engineer_jobs[1].id,
                clicked_at=now - timedelta(hours=24),
            ),
            UserJobClick(
                user_id=alice.id,
                job_id=software_engineer_jobs[2].id,
                clicked_at=now - timedelta(hours=12),
            ),
        ]
        db.add_all(clicks)

        db.commit()
        print("Seed complete: 2 users, 10 jobs, 3 clicks for alice, 0 clicks for bob.")
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
