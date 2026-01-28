from sqlalchemy import select, func
from sqlalchemy.orm import selectinload

from data.repositories.base_repository import BaseRepository
from data.models.adoption import Adoption


class AdoptionRepository(BaseRepository):
    def get_all(self):
        # ✅ Eager load relationships so UI can access adoption.pet / adoption.adopter
        stmt = (
            select(Adoption)
            .options(
                selectinload(Adoption.pet),
                selectinload(Adoption.adopter),
            )
            .order_by(Adoption.id.desc())
        )
        return list(self.db.execute(stmt).scalars().all())

    def get_by_id(self, adoption_id: int):
        stmt = (
            select(Adoption)
            .options(
                selectinload(Adoption.pet),
                selectinload(Adoption.adopter),
            )
            .where(Adoption.id == adoption_id)
        )
        return self.db.execute(stmt).scalar_one_or_none()

    def add(self, adoption: Adoption):
        self.db.add(adoption)
        return adoption

    def delete(self, adoption: Adoption):
        self.db.delete(adoption)

    def count_all(self) -> int:
        stmt = select(func.count(Adoption.id))
        return int(self.db.execute(stmt).scalar() or 0)

    def count_by_status(self):
        stmt = select(Adoption.status, func.count(Adoption.id)).group_by(Adoption.status)
        return self.db.execute(stmt).all()
