from sqlalchemy import select
from data.repositories.base_repository import BaseRepository
from data.models.user import User
from sqlalchemy import select, func


  


class UserRepository(BaseRepository):
    
    def get_by_username(self, username: str):
        stmt = select(User).where(User.username == username)
        return self.db.execute(stmt).scalar_one_or_none()

    def get_all(self):
        stmt = select(User).order_by(User.id.desc())
        return list(self.db.execute(stmt).scalars().all())

    def add(self, user: User):
        self.db.add(user)
        return user

    def delete(self, user: User):
        self.db.delete(user)

        


    def count_all(self) -> int:
        stmt = select(func.count(User.id))
        return int(self.db.execute(stmt).scalar() or 0)


        

