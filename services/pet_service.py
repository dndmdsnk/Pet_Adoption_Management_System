from data.session import DBSessionManager
from data.repositories.pet_repository import PetRepository
from data.models.pet import Pet


class PetService:
    def list_pets(self):
        with DBSessionManager() as db:
            return PetRepository(db).get_all()

    def get_pet(self, pet_id: int):
        with DBSessionManager() as db:
            return PetRepository(db).get_by_id(pet_id)

    def list_available_pets(self):
        with DBSessionManager() as db:
            return PetRepository(db).get_available()

    def search_pets(self, keyword="", species=None, status=None, age_min=0, age_max=50):
        with DBSessionManager() as db:
            return PetRepository(db).search(
                keyword=keyword,
                species=species,
                status=status,
                age_min=age_min,
                age_max=age_max
            )

    def create_pet(self, name, species, breed=None, age_years=None, gender=None, status=None, image_path=None):
        with DBSessionManager() as db:
            pet = Pet(
                name=name,
                species=species,
                breed=breed,
                age_years=age_years,
                gender=gender,
                status=status,
                image_path=image_path
            )
            PetRepository(db).add(pet)
            # commit handled by DBSessionManager

    def update_pet(self, pet_id: int, **fields):
        with DBSessionManager() as db:
            repo = PetRepository(db)
            pet = repo.get_by_id(pet_id)
            if not pet:
                raise ValueError("Pet not found.")

            for k, v in fields.items():
                setattr(pet, k, v)
            # commit handled by DBSessionManager

    def delete_pet(self, pet_id: int):
        with DBSessionManager() as db:
            repo = PetRepository(db)
            pet = repo.get_by_id(pet_id)
            if not pet:
                raise ValueError("Pet not found.")
            repo.delete(pet)
            # commit handled by DBSessionManager
