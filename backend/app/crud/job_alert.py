from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.job_alert import JobAlert
from app.schemas.job_alert import JobAlertCreate, JobAlertUpdate


class CRUDJobAlert(CRUDBase[JobAlert, JobAlertCreate, JobAlertUpdate]):
    def create_for_user(
        self,
        db: Session,
        obj_in: JobAlertCreate,
        user_id: UUID,
    ) -> JobAlert:
        db_obj = self.model(user_id=user_id, **obj_in.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_user_id(self, db: Session, user_id: UUID) -> list[JobAlert]:
        return list(
            db.scalars(
                select(JobAlert)
                .where(JobAlert.user_id == user_id)
                .order_by(JobAlert.created_at.desc())
            ).all()
        )


job_alert = CRUDJobAlert(JobAlert)
