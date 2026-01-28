import sys
from PySide6.QtWidgets import QApplication, QMessageBox

from data.db import Base, engine
from data import models  # noqa: F401 (ensures models are registered)
from services.auth_service import AuthService
from ui.login_window import LoginWindow
from controllers.auth_controller import AuthController
from config import APP_NAME

def init_db():
    Base.metadata.create_all(engine)
    AuthService().seed_default_admin_if_needed()

def main():
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)

    try:
        init_db()
    except Exception as e:
        QMessageBox.critical(None, "Database Error", f"Could not connect / initialize database.\n\n{e}")
        return 1

    login = LoginWindow()
    auth_controller = AuthController(login)
    login.show()
    return app.exec()

if __name__ == "__main__":
    raise SystemExit(main())
