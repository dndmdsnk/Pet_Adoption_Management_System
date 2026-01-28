from typing import List
from datetime import date
from data.session import DBSessionManager
from data.repositories.adoption_repository import AdoptionRepository
from data.repositories.pet_repository import PetRepository
from data.repositories.adopter_repository import AdopterRepository
from data.models.adoption import Adoption
from utils.enums import PetStatus
from services.log_service import LogService

class AdoptionService:
    def list_adoptions(self) -> List[Adoption]:
        with DBSessionManager() as db:
            return AdoptionRepository(db).get_all()

    def create_request(self, pet_id: int, adopter_id: int):
        with DBSessionManager() as db:
            pet = PetRepository(db).get_by_id(pet_id)
            adopter = AdopterRepository(db).get_by_id(adopter_id)
            if not pet:
                raise ValueError("Pet not found.")
            if not adopter:
                raise ValueError("Adopter not found.")
            if pet.status == PetStatus.ADOPTED:
                raise ValueError("This pet is already adopted.")
            AdoptionRepository(db).add(Adoption(pet_id=pet_id, adopter_id=adopter_id, status="Requested"))
            pet.status = PetStatus.RESERVED
        LogService().write(actor="system", action=f"Created adoption request pet#{pet_id} adopter#{adopter_id}")

    def approve(self, adoption_id: int):
        with DBSessionManager() as db:
            repo = AdoptionRepository(db)
            adoption = repo.get_by_id(adoption_id)
            if not adoption:
                raise ValueError("Request not found.")
            adoption.status = "Approved"
        LogService().write(actor="system", action=f"Approved adoption request #{adoption_id}")

    def reject(self, adoption_id: int):
        with DBSessionManager() as db:
            repo = AdoptionRepository(db)
            adoption = repo.get_by_id(adoption_id)
            if not adoption:
                raise ValueError("Request not found.")
            adoption.status = "Rejected"
            pet = PetRepository(db).get_by_id(adoption.pet_id)
            if pet and pet.status != PetStatus.ADOPTED:
                pet.status = PetStatus.AVAILABLE
        LogService().write(actor="system", action=f"Rejected adoption request #{adoption_id}")

    def complete(self, adoption_id: int, agreement_ref: str = ""):
        with DBSessionManager() as db:
            repo = AdoptionRepository(db)
            adoption = repo.get_by_id(adoption_id)
            if not adoption:
                raise ValueError("Request not found.")
            adoption.status = "Completed"
            adoption.adoption_date = date.today()
            adoption.agreement_ref = (agreement_ref or "").strip() or None
            pet = PetRepository(db).get_by_id(adoption.pet_id)
            if pet:
                pet.status = PetStatus.ADOPTED
        LogService().write(actor="system", action=f"Completed adoption #{adoption_id}")
