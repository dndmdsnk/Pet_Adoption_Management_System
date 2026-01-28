from sqlalchemy import select, func, or_, and_

from data.repositories.base_repository import BaseRepository
from data.models.pet import Pet
from utils.enums import PetStatus


class PetRepository(BaseRepository):
    # ---------- CRUD ----------
    def get_all(self):
        stmt = select(Pet).order_by(Pet.id.desc())
        return list(self.db.execute(stmt).scalars().all())

    def get_by_id(self, pet_id: int):
        stmt = select(Pet).where(Pet.id == pet_id)
        return self.db.execute(stmt).scalar_one_or_none()

    def add(self, pet: Pet):
        self.db.add(pet)
        return pet

    def delete(self, pet: Pet):
        self.db.delete(pet)

    # ---------- DASHBOARD ----------
    def count_all(self) -> int:
        stmt = select(func.count(Pet.id))
        return int(self.db.execute(stmt).scalar() or 0)

    def count_by_status(self):
        stmt = select(Pet.status, func.count(Pet.id)).group_by(Pet.status)
        return self.db.execute(stmt).all()

    # ---------- ADOPTION REQUEST DROPDOWN ----------
    def get_available(self):
        stmt = (
            select(Pet)
            .where(Pet.status == PetStatus.AVAILABLE)
            .order_by(Pet.id.desc())
        )
        return list(self.db.execute(stmt).scalars().all())

    # ✅ Typo-safe alias (optional)
    def get_availble(self):
        return self.get_available()

    # ---------- SEARCH / FILTER ----------
    def search(self, keyword="", species=None, status=None, age_min=0, age_max=50):
        """
        keyword: matches name or breed (contains)
        species: Enum or None
        status: Enum or None
        age_min/age_max: filter age_years (NULL ages are allowed and will still appear)
        """
        stmt = select(Pet)

        if keyword:
            like = f"%{keyword}%"
            # MySQL doesn't support ILIKE; LIKE is usually case-insensitive depending on collation.
            stmt = stmt.where(or_(Pet.name.like(like), Pet.breed.like(like)))

        if species is not None:
            stmt = stmt.where(Pet.species == species)

        if status is not None:
            stmt = stmt.where(Pet.status == status)

        # Keep NULL ages, but filter numeric ages into range
        stmt = stmt.where(
            or_(
                Pet.age_years.is_(None),
                and_(Pet.age_years >= age_min, Pet.age_years <= age_max)
            )
        )

        stmt = stmt.order_by(Pet.id.desc())
        return list(self.db.execute(stmt).scalars().all())
