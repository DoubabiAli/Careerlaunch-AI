from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.cv import CV
from app.schemas.cv import CVCreate, CVUpdate


class CRUDCV(CRUDBase[CV, CVCreate, CVUpdate]):
    def create_for_profile(
        self,
        db: Session,
        obj_in: CVCreate,
        profile_id: UUID,
    ) -> CV:
        db_obj = self.model(profile_id=profile_id, **obj_in.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_profile_id(self, db: Session, profile_id: UUID) -> list[CV]:
        return list(
            db.scalars(
                select(CV)
                .where(CV.profile_id == profile_id)
                .order_by(CV.created_at.desc())
            ).all()
        )


cv = CRUDCV(CV)
