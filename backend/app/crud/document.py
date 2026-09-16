from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.document import Document
from app.schemas.document import DocumentCreate, DocumentUpdate


class CRUDDocument(CRUDBase[Document, DocumentCreate, DocumentUpdate]):
    def create_for_profile(
        self,
        db: Session,
        obj_in: DocumentCreate,
        profile_id: UUID,
    ) -> Document:
        db_obj = self.model(profile_id=profile_id, **obj_in.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_profile_id(
        self,
        db: Session,
        profile_id: UUID,
    ) -> list[Document]:
        return list(
            db.scalars(
                select(Document)
                .where(Document.profile_id == profile_id)
                .order_by(Document.uploaded_at.desc())
            ).all()
        )


document = CRUDDocument(Document)
