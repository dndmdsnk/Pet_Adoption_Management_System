from sqlalchemy import select
from data.repositories.base_repository import BaseRepository
from data.models.adopter import Adopter
from sqlalchemy import select, func

class AdopterRepository(BaseRepository):
    def get_all(self):
        stmt = select(Adopter).order_by(Adopter.id.desc())
        return list(self.db.execute(stmt).scalars().all())

    def get_by_id(self, adopter_id: int):
        stmt = select(Adopter).where(Adopter.id == adopter_id)
        return self.db.execute(stmt).scalar_one_or_none()

    def add(self, adopter: Adopter):
        self.db.add(adopter)
        return adopter

    def delete(self, adopter: Adopter):
        self.db.delete(adopter)

       


    def count_all(self) -> int:
        stmt = select(func.count(Adopter.id))
        return int(self.db.execute(stmt).scalar() or 0)

