from PySide6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QComboBox, QPushButton
from utils.enums import Role

class UserDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Add User")
        self.setMinimumWidth(380)

        layout = QVBoxLayout(self)

        self.txt_username = QLineEdit()
        self.txt_password = QLineEdit()
        self.txt_password.setEchoMode(QLineEdit.Password)

        self.cmb_role = QComboBox()
        self.cmb_role.addItems([r.value for r in Role])

        layout.addWidget(QLabel("Username"))
        layout.addWidget(self.txt_username)
        layout.addWidget(QLabel("Password"))
        layout.addWidget(self.txt_password)
        layout.addWidget(QLabel("Role"))
        layout.addWidget(self.cmb_role)

        btns = QHBoxLayout()
        self.btn_ok = QPushButton("Create")
        self.btn_cancel = QPushButton("Cancel")
        self.btn_ok.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)
        btns.addStretch(1)
        btns.addWidget(self.btn_cancel)
        btns.addWidget(self.btn_ok)
        layout.addLayout(btns)
