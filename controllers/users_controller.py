from PySide6.QtWidgets import QMessageBox, QDialog

from services.auth_service import AuthService
from ui.dialogs.user_dialog import UserDialog
from utils.enums import Role
from utils.validators import require_non_empty


class UsersController:
    def __init__(self, view, current_user):
        self.view = view
        self.current_user = current_user
        self.service = AuthService()

        self.view.btn_add.clicked.connect(self.add_user)
        self.view.btn_delete.clicked.connect(self.delete_user)
        self.view.btn_refresh.clicked.connect(self.load)

        self.load()

    def load(self):
        users = self.service.list_users()
        self.view.populate(users)

    def _selected_username(self):
        row = self.view.table.currentRow()
        if row < 0:
            return None
        item = self.view.table.item(row, 1)  # Username column
        return item.text() if item else None

    def add_user(self):
        dlg = UserDialog(parent=self.view)

        # ✅ PySide6 correct dialog result check
        if dlg.exec() != QDialog.DialogCode.Accepted:
            return

        try:
            username = require_non_empty(dlg.txt_username.text(), "Username")
            password = require_non_empty(dlg.txt_password.text(), "Password")
            role = Role(dlg.cmb_role.currentText())

            self.service.create_user(username, password, role)
            self.load()

        except Exception as e:
            QMessageBox.critical(self.view, "Create User Failed", str(e))

    def delete_user(self):
        username = self._selected_username()
        if not username:
            QMessageBox.information(self.view, "Select", "Select a user first.")
            return

        if username == self.current_user.username:
            QMessageBox.warning(self.view, "Not Allowed", "You cannot delete the currently logged-in user.")
            return

        confirm = QMessageBox.question(self.view, "Confirm", f"Delete user '{username}'?")
        if confirm != QMessageBox.StandardButton.Yes:
            return

        try:
            self.service.delete_user(username)
            self.load()
        except Exception as e:
            QMessageBox.critical(self.view, "Delete User Failed", str(e))
