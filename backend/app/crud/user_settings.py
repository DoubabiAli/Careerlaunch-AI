from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.user_settings import UserSettings
from app.schemas.user_settings import UserSettingsCreate, UserSettingsUpdate


class CRUDUserSettings(
    CRUDBase[UserSettings, UserSettingsCreate, UserSettingsUpdate]
):
    def get_by_user_id(
        self,
        db: Session,
        user_id: UUID,
    ) -> UserSettings | None:
        return db.scalar(
            select(UserSettings).where(UserSettings.user_id == user_id)
        )

    def create_for_user(
        self,
        db: Session,
        obj_in: UserSettingsCreate,
        user_id: UUID,
    ) -> UserSettings:
        db_obj = self.model(user_id=user_id, **obj_in.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj


user_settings = CRUDUserSettings(UserSettings)
