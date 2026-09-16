from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.job_preference import JobPreference
from app.schemas.job_preference import JobPreferenceCreate, JobPreferenceUpdate


class CRUDJobPreference(
    CRUDBase[JobPreference, JobPreferenceCreate, JobPreferenceUpdate]
):
    def get_by_user_id(
        self,
        db: Session,
        user_id: UUID,
    ) -> JobPreference | None:
        return db.scalar(
            select(JobPreference).where(JobPreference.user_id == user_id)
        )

    def create_for_user(
        self,
        db: Session,
        obj_in: JobPreferenceCreate,
        user_id: UUID,
    ) -> JobPreference:
        db_obj = self.model(user_id=user_id, **obj_in.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj


job_preference = CRUDJobPreference(JobPreference)
