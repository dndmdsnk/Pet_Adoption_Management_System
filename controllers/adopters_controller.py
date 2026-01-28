from PySide6.QtWidgets import QMessageBox, QDialog

from services.adopter_service import AdopterService
from ui.dialogs.adopter_dialog import AdopterDialog
from utils.validators import require_non_empty


class AdoptersController:
    def __init__(self, view, current_user):
        self.view = view
        self.current_user = current_user
        self.service = AdopterService()

        self.view.btn_add.clicked.connect(self.add_adopter)
        self.view.btn_edit.clicked.connect(self.edit_adopter)
        self.view.btn_delete.clicked.connect(self.delete_adopter)
        self.view.btn_refresh.clicked.connect(self.load)

        self.load()

    def load(self):
        adopters = self.service.list_adopters()
        self.view.populate(adopters)

    def _selected_adopter_id(self):
        row = self.view.table.currentRow()
        if row < 0:
            return None
        item = self.view.table.item(row, 0)  # ID column
        return int(item.text()) if item else None

    def add_adopter(self):
        dlg = AdopterDialog(parent=self.view)

        # ✅ PySide6 correct dialog result check
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return

        try:
            full_name = require_non_empty(dlg.txt_name.text(), "Full name")

            self.service.create_adopter(
                full_name=full_name,
                phone=dlg.txt_phone.text(),
                email=dlg.txt_email.text(),
                address=dlg.txt_address.text(),
                eligibility_status=dlg.cmb_status.currentText(),
                notes=dlg.txt_notes.toPlainText(),
            )
            self.load()

        except Exception as e:
            QMessageBox.critical(self.view, "Save Failed", str(e))

    def edit_adopter(self):
        adopter_id = self._selected_adopter_id()
        if not adopter_id:
            QMessageBox.information(self.view, "Select", "Please select an adopter first.")
            return

        adopters = self.service.list_adopters()
        adopter = next((a for a in adopters if a.id == adopter_id), None)
        if not adopter:
            QMessageBox.warning(self.view, "Error", "Adopter not found.")
            return

        dlg = AdopterDialog(parent=self.view, adopter=adopter)

        # ✅ PySide6 correct dialog result check
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return

        try:
            full_name = require_non_empty(dlg.txt_name.text(), "Full name")

            self.service.update_adopter(
                adopter_id,
                full_name=full_name.strip(),
                phone=(dlg.txt_phone.text() or "").strip() or None,
                email=(dlg.txt_email.text() or "").strip() or None,
                address=(dlg.txt_address.text() or "").strip() or None,
                eligibility_status=dlg.cmb_status.currentText(),
                notes=(dlg.txt_notes.toPlainText() or "").strip() or None,
            )
            self.load()

        except Exception as e:
            QMessageBox.critical(self.view, "Update Failed", str(e))

    def delete_adopter(self):
        adopter_id = self._selected_adopter_id()
        if not adopter_id:
            QMessageBox.information(self.view, "Select", "Please select an adopter first.")
            return

        confirm = QMessageBox.question(self.view, "Confirm", "Delete selected adopter?")
        if confirm != QMessageBox.StandardButton.Yes:
            return

        try:
            self.service.delete_adopter(adopter_id)
            self.load()
        except Exception as e:
            QMessageBox.critical(self.view, "Delete Failed", str(e))
