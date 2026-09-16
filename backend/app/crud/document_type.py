from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.document_type import DocumentType
from app.schemas.document_type import DocumentTypeCreate, DocumentTypeUpdate


class CRUDDocumentType(
    CRUDBase[DocumentType, DocumentTypeCreate, DocumentTypeUpdate]
):
    def get_by_name(self, db: Session, name: str) -> DocumentType | None:
        return db.scalar(
            select(DocumentType).where(DocumentType.name == name)
        )


document_type = CRUDDocumentType(DocumentType)
