from PySide6.QtWidgets import QMessageBox
from services.auth_service import AuthService
from ui.main_window import MainWindow


class AuthController:
    def __init__(self, login_window):
        self.login_window = login_window
        self.service = AuthService()
        self.main_window = None  # keep reference

        self.login_window.btn_login.clicked.connect(self.on_login)

    def on_login(self):
        username = self.login_window.txt_username.text().strip()
        password = self.login_window.txt_password.text()

        user = self.service.authenticate(username, password)
        if not user:
            QMessageBox.warning(
                self.login_window,
                "Login Failed",
                "Invalid username or password."
            )
            return

        # ✅ MUST be inside this method
        self.main_window = MainWindow(current_user=user)
        self.main_window.show()
        self.login_window.close()
