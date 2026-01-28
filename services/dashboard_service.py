from data.session import DBSessionManager
from data.repositories.user_repository import UserRepository
from data.repositories.pet_repository import PetRepository
from data.repositories.adopter_repository import AdopterRepository
from data.repositories.adoption_repository import AdoptionRepository


class DashboardService:
    def get_counts(self) -> dict:
        with DBSessionManager() as db:
            return {
                "users": UserRepository(db).count_all(),
                "pets": PetRepository(db).count_all(),
                "adopters": AdopterRepository(db).count_all(),
                "adoptions": AdoptionRepository(db).count_all(),
            }

    def pets_by_status(self) -> dict:
        with DBSessionManager() as db:
            rows = PetRepository(db).count_by_status()
            # normalize to dict { "Available": 10, "Adopted": 5, ... }
            return {str(status.value): int(count) for status, count in rows}

    def adoptions_by_status(self) -> dict:
        with DBSessionManager() as db:
            rows = AdoptionRepository(db).count_by_status()
            return {str(status): int(count) for status, count in rows}
