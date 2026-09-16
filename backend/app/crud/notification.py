from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.notification import Notification
from app.schemas.notification import NotificationCreate, NotificationUpdate


class CRUDNotification(
    CRUDBase[Notification, NotificationCreate, NotificationUpdate]
):
    def create_for_user(
        self,
        db: Session,
        obj_in: NotificationCreate,
        user_id: UUID,
    ) -> Notification:
        db_obj = self.model(user_id=user_id, **obj_in.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_user_id(
        self,
        db: Session,
        user_id: UUID,
        unread_only: bool = False,
    ) -> list[Notification]:
        statement = select(Notification).where(Notification.user_id == user_id)
        if unread_only:
            statement = statement.where(Notification.is_read.is_(False))
        statement = statement.order_by(Notification.created_at.desc())
        return list(db.scalars(statement).all())


notification = CRUDNotification(Notification)
