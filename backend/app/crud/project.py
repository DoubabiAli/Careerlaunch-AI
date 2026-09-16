from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.project import Project
from app.schemas.project import ProjectCreate, ProjectUpdate


class CRUDProject(
    CRUDBase[Project, ProjectCreate, ProjectUpdate]
):
    def create_for_profile(
        self,
        db: Session,
        obj_in: ProjectCreate,
        profile_id: UUID,
    ) -> Project:
        db_obj = self.model(
            profile_id=profile_id,
            **obj_in.model_dump(),
        )

        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)

        return db_obj

    def get_by_profile_id(
        self,
        db: Session,
        profile_id: UUID,
    ) -> list[Project]:
        return list(
            db.scalars(
                select(Project)
                .where(Project.profile_id == profile_id)
                .order_by(Project.start_date.desc())
            ).all()
        )


project = CRUDProject(Project)
