from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.job_offer import JobOffer
from app.schemas.job_offer import JobOfferCreate, JobOfferUpdate


class CRUDJobOffer(CRUDBase[JobOffer, JobOfferCreate, JobOfferUpdate]):
    def get_by_external_id(
        self,
        db: Session,
        external_id: str,
    ) -> JobOffer | None:
        return db.scalar(
            select(JobOffer).where(JobOffer.external_id == external_id)
        )

    def get_by_company_id(
        self,
        db: Session,
        company_id: UUID,
    ) -> list[JobOffer]:
        return list(
            db.scalars(
                select(JobOffer)
                .where(JobOffer.company_id == company_id)
                .order_by(JobOffer.published_at.desc())
            ).all()
        )


job_offer = CRUDJobOffer(JobOffer)
