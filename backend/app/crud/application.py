from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.application import Application
from app.schemas.application import ApplicationCreate, ApplicationUpdate


class CRUDApplication(
    CRUDBase[Application, ApplicationCreate, ApplicationUpdate]
):
    def create_for_profile(
        self,
        db: Session,
        obj_in: ApplicationCreate,
        profile_id: UUID,
    ) -> Application:
        data = obj_in.model_dump(
            mode="json",
            include={
                "job_offer_id",
                "cv_id",
                "status",
                "applied_at",
            },
        )
        db_obj = self.model(profile_id=profile_id, **data)
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def update(
        self,
        db: Session,
        db_obj: Application,
        obj_in: ApplicationUpdate,
    ) -> Application:
        update_data = obj_in.model_dump(
            mode="json",
            exclude_unset=True,
            include={
                "job_offer_id",
                "cv_id",
                "status",
                "applied_at",
            },
        )
        for field, value in update_data.items():
            setattr(db_obj, field, value)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_profile_id(
        self,
        db: Session,
        profile_id: UUID,
    ) -> list[Application]:
        return list(
            db.scalars(
                select(Application)
                .where(Application.profile_id == profile_id)
                .order_by(Application.applied_at.desc())
            ).all()
        )

    def get_by_profile_and_job_offer(
        self,
        db: Session,
        profile_id: UUID,
        job_offer_id: UUID,
    ) -> Application | None:
        return db.scalar(
            select(Application).where(
                Application.profile_id == profile_id,
                Application.job_offer_id == job_offer_id,
            )
        )


application = CRUDApplication(Application)
