from PySide6.QtWidgets import QMessageBox, QDialog

from services.adoption_service import AdoptionService
from services.pet_service import PetService
from services.adopter_service import AdopterService
from ui.dialogs.adoption_request_dialog import AdoptionRequestDialog


class AdoptionsController:
    def __init__(self, view, current_user):
        self.view = view
        self.current_user = current_user
        self.service = AdoptionService()

        self.view.btn_request.clicked.connect(self.create_request)
        self.view.btn_approve.clicked.connect(self.approve)
        self.view.btn_reject.clicked.connect(self.reject)
        self.view.btn_complete.clicked.connect(self.complete)
        self.view.btn_refresh.clicked.connect(self.load)

        self.load()

    def load(self):
        adoptions = self.service.list_adoptions()
        self.view.populate(adoptions)

    def _selected_id(self):
        row = self.view.table.currentRow()
        if row < 0:
            return None
        item = self.view.table.item(row, 0)
        return int(item.text()) if item else None

    # ✅ DROPDOWN-BASED REQUEST (CORRECTLY INDENTED)
    def create_request(self):
        dlg = AdoptionRequestDialog(parent=self.view)

        try:
            available_pets = PetService().list_available_pets()
            adopters = AdopterService().list_adopters()

            if not available_pets:
                QMessageBox.information(self.view, "No Pets", "No available pets found.")
                return

            if not adopters:
                QMessageBox.information(self.view, "No Adopters", "No adopters found.")
                return

            dlg.set_pets(available_pets)
            dlg.set_adopters(adopters)

        except Exception as e:
            QMessageBox.critical(self.view, "Load Failed", str(e))
            return

        if dlg.exec() != QDialog.DialogCode.Accepted:
            return

        try:
            pet_id = dlg.selected_pet_id()
            adopter_id = dlg.selected_adopter_id()

            if not pet_id:
                raise ValueError("Please select a pet.")
            if not adopter_id:
                raise ValueError("Please select an adopter.")

            self.service.create_request(int(pet_id), int(adopter_id))
            self.load()

        except Exception as e:
            QMessageBox.critical(self.view, "Create Request Failed", str(e))

    def approve(self):
        adoption_id = self._selected_id()
        if not adoption_id:
            QMessageBox.information(self.view, "Select", "Select a request first.")
            return

        try:
            self.service.approve(adoption_id)
            self.load()
        except Exception as e:
            QMessageBox.critical(self.view, "Approve Failed", str(e))

    def reject(self):
        adoption_id = self._selected_id()
        if not adoption_id:
            QMessageBox.information(self.view, "Select", "Select a request first.")
            return

        try:
            self.service.reject(adoption_id)
            self.load()
        except Exception as e:
            QMessageBox.critical(self.view, "Reject Failed", str(e))

    def complete(self):
        adoption_id = self._selected_id()
        if not adoption_id:
            QMessageBox.information(self.view, "Select", "Select a request first.")
            return

        try:
            agreement_ref = self.view.txt_agreement_ref.text().strip()
            self.service.complete(adoption_id, agreement_ref)
            self.view.txt_agreement_ref.setText("")
            self.load()
        except Exception as e:
            QMessageBox.critical(self.view, "Complete Failed", str(e))
