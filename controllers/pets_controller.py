from PySide6.QtWidgets import QMessageBox, QDialog

from services.pet_service import PetService
from ui.dialogs.pet_dialog import PetDialog
from utils.enums import Species, PetStatus
from utils.validators import require_non_empty, to_int


class PetsController:
    def __init__(self, view, current_user):
        self.view = view
        self.current_user = current_user
        self.service = PetService()

        # CRUD
        self.view.btn_add.clicked.connect(self.add_pet)
        self.view.btn_edit.clicked.connect(self.edit_pet)
        self.view.btn_delete.clicked.connect(self.delete_pet)
        self.view.btn_refresh.clicked.connect(self.search)  # keep filters applied

        # Search/filter (if present)
        if hasattr(self.view, "btn_search"):
            self.view.btn_search.clicked.connect(self.search)
        if hasattr(self.view, "btn_clear"):
            self.view.btn_clear.clicked.connect(self.clear_filters)
        if hasattr(self.view, "txt_keyword"):
            self.view.txt_keyword.returnPressed.connect(self.search)

        # Preview panel update on table selection
        if hasattr(self.view, "table") and self.view.table is not None:
            self.view.table.itemSelectionChanged.connect(self.on_selection_changed)

        # initial load
        self.search()

    # ---------------- Helpers ----------------
    def _selected_pet_id(self):
        row = self.view.table.currentRow()
        if row < 0:
            return None
        item = self.view.table.item(row, 0)
        return int(item.text()) if item else None

    # ---------------- Load / Search ----------------
    def search(self):
        """
        Loads pets using filters if the PetsPage has them, otherwise loads all.
        """
        try:
            if hasattr(self.view, "txt_keyword"):
                keyword = (self.view.txt_keyword.text() or "").strip()

                species_txt = self.view.cmb_species.currentText()
                status_txt = self.view.cmb_status.currentText()

                species = None if species_txt == "All" else Species(species_txt)
                status = None if status_txt == "All" else PetStatus(status_txt)

                age_min = int(self.view.sp_age_min.value())
                age_max = int(self.view.sp_age_max.value())
                if age_min > age_max:
                    raise ValueError("Age Min cannot be greater than Age Max.")

                pets = self.service.search_pets(
                    keyword=keyword,
                    species=species,
                    status=status,
                    age_min=age_min,
                    age_max=age_max
                )
            else:
                pets = self.service.list_pets()

            self.view.populate(pets)

            # Trigger preview for first/selected row
            self.on_selection_changed()

        except Exception as e:
            QMessageBox.critical(self.view, "Search Failed", str(e))

    def clear_filters(self):
        try:
            if hasattr(self.view, "reset_filters"):
                self.view.reset_filters()
            self.search()
        except Exception as e:
            QMessageBox.critical(self.view, "Error", str(e))

    # ---------------- Preview ----------------
    def on_selection_changed(self):
        """
        Updates right-side preview panel when a row is selected.
        """
        pet_id = None
        try:
            pet_id = self._selected_pet_id()
        except Exception:
            pet_id = None

        if not pet_id:
            if hasattr(self.view, "clear_preview"):
                self.view.clear_preview()
            return

        try:
            pet = self.service.get_pet(pet_id)
            if pet and hasattr(self.view, "show_preview"):
                self.view.show_preview(pet)
        except Exception:
            # Don't block UI if preview fails
            pass

    # ---------------- CRUD ----------------
    def add_pet(self):
        dlg = PetDialog(parent=self.view)
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return

        try:
            name = require_non_empty(dlg.txt_name.text(), "Name")
            species = Species(dlg.cmb_species.currentText())
            breed = (dlg.txt_breed.text() or "").strip() or None
            age = to_int(dlg.txt_age.text(), "Age", default=0) or None
            gender = (dlg.cmb_gender.currentText() or "").strip() or None
            status = PetStatus(dlg.cmb_status.currentText())

            image_path = None
            if hasattr(dlg, "save_image_if_needed"):
                image_path = dlg.save_image_if_needed()

            self.service.create_pet(
                name=name.strip(),
                species=species,
                breed=breed,
                age_years=age,
                gender=gender,
                status=status,
                image_path=image_path
            )

            self.search()

        except Exception as e:
            QMessageBox.critical(self.view, "Save Failed", str(e))

    def edit_pet(self):
        pet_id = self._selected_pet_id()
        if not pet_id:
            QMessageBox.information(self.view, "Select", "Please select a pet first.")
            return

        try:
            pet = self.service.get_pet(pet_id)
            if not pet:
                QMessageBox.warning(self.view, "Error", "Pet not found.")
                return

            dlg = PetDialog(parent=self.view, pet=pet)
            if dlg.exec() != QDialog.DialogCode.Accepted:
                return

            name = require_non_empty(dlg.txt_name.text(), "Name")
            species = Species(dlg.cmb_species.currentText())
            breed = (dlg.txt_breed.text() or "").strip() or None
            age = to_int(dlg.txt_age.text(), "Age", default=0) or None
            gender = (dlg.cmb_gender.currentText() or "").strip() or None
            status = PetStatus(dlg.cmb_status.currentText())

            image_path = None
            if hasattr(dlg, "save_image_if_needed"):
                image_path = dlg.save_image_if_needed()

            self.service.update_pet(
                pet_id,
                name=name.strip(),
                species=species,
                breed=breed,
                age_years=age,
                gender=gender,
                status=status,
                image_path=image_path
            )

            self.search()

        except Exception as e:
            QMessageBox.critical(self.view, "Update Failed", str(e))

    def delete_pet(self):
        pet_id = self._selected_pet_id()
        if not pet_id:
            QMessageBox.information(self.view, "Select", "Please select a pet first.")
            return

        confirm = QMessageBox.question(self.view, "Confirm", "Delete selected pet?")
        if confirm != QMessageBox.StandardButton.Yes:
            return

        try:
            self.service.delete_pet(pet_id)
            self.search()
        except Exception as e:
            QMessageBox.critical(self.view, "Delete Failed", str(e))
