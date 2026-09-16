from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.job_source import JobSource
from app.schemas.job_source import JobSourceCreate, JobSourceUpdate


class CRUDJobSource(CRUDBase[JobSource, JobSourceCreate, JobSourceUpdate]):
    def get_by_name(self, db: Session, name: str) -> JobSource | None:
        return db.scalar(
            select(JobSource).where(JobSource.name == name)
        )


job_source = CRUDJobSource(JobSource)
