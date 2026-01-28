from PySide6.QtWidgets import QWidget, QVBoxLayout, QGroupBox, QLabel, QLineEdit, QPushButton, QMessageBox
from services.auth_service import AuthService
from utils.validators import require_non_empty

class SettingsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.auth = AuthService()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        box = QGroupBox("Change Password")
        b = QVBoxLayout(box)

        self.txt_username = QLineEdit()
        self.txt_username.setPlaceholderText("Username")

        self.txt_new_password = QLineEdit()
        self.txt_new_password.setPlaceholderText("New password")
        self.txt_new_password.setEchoMode(QLineEdit.Password)

        self.btn_change = QPushButton("Change Password")
        self.btn_change.clicked.connect(self.change_password)

        b.addWidget(QLabel("Change password for a user. (Tip: change the default admin password after first login.)"))
        b.addWidget(self.txt_username)
        b.addWidget(self.txt_new_password)
        b.addWidget(self.btn_change)

        layout.addWidget(box)
        layout.addStretch(1)

    def change_password(self):
        try:
            username = require_non_empty(self.txt_username.text(), "Username")
            new_pw = require_non_empty(self.txt_new_password.text(), "New password")
            self.auth.change_password(username, new_pw)
            QMessageBox.information(self, "Done", "Password updated.")
            self.txt_new_password.setText("")
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))
