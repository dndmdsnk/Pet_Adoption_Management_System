from typing import List
from data.session import DBSessionManager
from data.repositories.adopter_repository import AdopterRepository
from data.models.adopter import Adopter
from services.log_service import LogService

class AdopterService:
    def list_adopters(self) -> List[Adopter]:
        with DBSessionManager() as db:
            return AdopterRepository(db).get_all()

    def create_adopter(self, full_name: str, phone: str, email: str, address: str, eligibility_status: str, notes: str):
        with DBSessionManager() as db:
            AdopterRepository(db).add(Adopter(
                full_name=full_name.strip(),
                phone=(phone or "").strip() or None,
                email=(email or "").strip() or None,
                address=(address or "").strip() or None,
                eligibility_status=(eligibility_status or "Pending").strip(),
                notes=(notes or "").strip() or None,
            ))
        LogService().write(actor="system", action=f"Created adopter: {full_name}")

    def update_adopter(self, adopter_id: int, **fields):
        with DBSessionManager() as db:
            repo = AdopterRepository(db)
            adopter = repo.get_by_id(adopter_id)
            if not adopter:
                raise ValueError("Adopter not found.")
            for k, v in fields.items():
                if hasattr(adopter, k):
                    setattr(adopter, k, v)
        LogService().write(actor="system", action=f"Updated adopter #{adopter_id}")

    def delete_adopter(self, adopter_id: int):
        with DBSessionManager() as db:
            repo = AdopterRepository(db)
            adopter = repo.get_by_id(adopter_id)
            if not adopter:
                return
            repo.delete(adopter)
        LogService().write(actor="system", action=f"Deleted adopter #{adopter_id}")
