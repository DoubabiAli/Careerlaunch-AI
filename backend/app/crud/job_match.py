from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.job_match import JobMatch
from app.schemas.job_match import JobMatchCreate, JobMatchUpdate


class CRUDJobMatch(CRUDBase[JobMatch, JobMatchCreate, JobMatchUpdate]):
    def create_for_profile(
        self,
        db: Session,
        obj_in: JobMatchCreate,
        profile_id: UUID,
    ) -> JobMatch:
        db_obj = self.model(profile_id=profile_id, **obj_in.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_profile_id(self, db: Session, profile_id: UUID) -> list[JobMatch]:
        return list(
            db.scalars(
                select(JobMatch)
                .where(JobMatch.profile_id == profile_id)
                .order_by(JobMatch.compatibility_score.desc())
            ).all()
        )

    def get_by_profile_and_job_offer(
        self,
        db: Session,
        profile_id: UUID,
        job_offer_id: UUID,
    ) -> JobMatch | None:
        return db.scalar(
            select(JobMatch).where(
                JobMatch.profile_id == profile_id,
                JobMatch.job_offer_id == job_offer_id,
            )
        )


job_match = CRUDJobMatch(JobMatch)
