from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.activity_log import ActivityLog
from app.schemas.activity_log import ActivityLogCreate


class CRUDActivityLog(CRUDBase[ActivityLog, ActivityLogCreate, ActivityLogCreate]):
    def create_for_user(
        self,
        db: Session,
        obj_in: ActivityLogCreate,
        user_id: UUID,
    ) -> ActivityLog:
        db_obj = self.model(user_id=user_id, **obj_in.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_user_id(
        self,
        db: Session,
        user_id: UUID,
    ) -> list[ActivityLog]:
        return list(
            db.scalars(
                select(ActivityLog)
                .where(ActivityLog.user_id == user_id)
                .order_by(ActivityLog.created_at.desc())
            ).all()
        )


activity_log = CRUDActivityLog(ActivityLog)
