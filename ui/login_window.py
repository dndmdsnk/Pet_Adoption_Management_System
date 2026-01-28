from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton
from PySide6.QtCore import Qt
from config import APP_NAME

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(f"{APP_NAME} - Login")
        self.setFixedSize(420, 260)

        outer = QVBoxLayout(self)
        outer.setContentsMargins(24, 24, 24, 24)
        outer.setSpacing(12)

        title = QLabel(APP_NAME)
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("font-size: 16px; font-weight: 700;")

        subtitle = QLabel("Please sign in to continue")
        subtitle.setAlignment(Qt.AlignCenter)
        subtitle.setStyleSheet("color: #6b7280;")

        self.txt_username = QLineEdit()
        self.txt_username.setPlaceholderText("Username")

        self.txt_password = QLineEdit()
        self.txt_password.setPlaceholderText("Password")
        self.txt_password.setEchoMode(QLineEdit.Password)

        self.btn_login = QPushButton("Login")
        self.btn_login.setDefault(True)

        outer.addWidget(title)
        outer.addWidget(subtitle)
        outer.addSpacing(8)
        outer.addWidget(self.txt_username)
        outer.addWidget(self.txt_password)
        outer.addSpacing(8)
        outer.addWidget(self.btn_login)
