from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.company import Company
from app.schemas.company import CompanyCreate, CompanyUpdate


class CRUDCompany(
    CRUDBase[Company, CompanyCreate, CompanyUpdate]
):
    def get_by_name(
        self,
        db: Session,
        name: str,
    ) -> Company | None:
        return db.scalar(
            select(Company).where(Company.name == name)
        )


company = CRUDCompany(Company)
