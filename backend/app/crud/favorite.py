from uuid import UUID

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.crud.base import CRUDBase
from app.models.favorite import Favorite
from app.schemas.favorite import FavoriteCreate


class CRUDFavorite(CRUDBase[Favorite, FavoriteCreate, FavoriteCreate]):
    def create_for_profile(
        self,
        db: Session,
        obj_in: FavoriteCreate,
        profile_id: UUID,
    ) -> Favorite:
        db_obj = self.model(profile_id=profile_id, **obj_in.model_dump())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_by_profile_id(
        self,
        db: Session,
        profile_id: UUID,
    ) -> list[Favorite]:
        return list(
            db.scalars(
                select(Favorite)
                .where(Favorite.profile_id == profile_id)
                .order_by(Favorite.created_at.desc())
            ).all()
        )

    def get_by_profile_and_job_offer(
        self,
        db: Session,
        profile_id: UUID,
        job_offer_id: UUID,
    ) -> Favorite | None:
        return db.scalar(
            select(Favorite).where(
                Favorite.profile_id == profile_id,
                Favorite.job_offer_id == job_offer_id,
            )
        )


favorite = CRUDFavorite(Favorite)
