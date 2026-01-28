from PySide6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QFrame, QLabel, QPushButton,
    QStackedWidget, QMessageBox
)
from PySide6.QtCore import Qt

from config import APP_NAME
from ui.styles import APP_STYLESHEET

from ui.pages.dashboard_page import DashboardPage
from ui.pages.pets_page import PetsPage
from ui.pages.adopters_page import AdoptersPage
from ui.pages.adoptions_page import AdoptionsPage
from ui.pages.users_page import UsersPage
from ui.pages.settings_page import SettingsPage

from controllers.dashboard_controller import DashboardController
from controllers.pets_controller import PetsController
from controllers.adopters_controller import AdoptersController
from controllers.adoptions_controller import AdoptionsController
from controllers.users_controller import UsersController

from utils.enums import Role


class MainWindow(QMainWindow):
    def __init__(self, current_user):
        super().__init__()

        self.current_user = current_user

        self.setWindowTitle(APP_NAME)
        self.resize(1100, 700)
        self.setStyleSheet(APP_STYLESHEET)

        # ---------------- Root Layout ----------------
        root = QWidget()
        self.setCentralWidget(root)

        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        # ---------------- Sidebar ----------------
        self.sidebar = QFrame()
        self.sidebar.setObjectName("Sidebar")
        self.sidebar.setFixedWidth(240)

        side = QVBoxLayout(self.sidebar)
        side.setContentsMargins(16, 16, 16, 16)
        side.setSpacing(8)

        app_title = QLabel("Pet Adoption")
        app_title.setObjectName("AppTitle")
        app_title.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)

        user_lbl = QLabel(
            f"User: {self.current_user.username}\nRole: {self.current_user.role.value}"
        )
        user_lbl.setStyleSheet("color: #9ca3af; font-size: 12px;")

        side.addWidget(app_title)
        side.addWidget(user_lbl)
        side.addSpacing(12)

        self.btn_dashboard = self._nav_button("Dashboard")
        self.btn_pets = self._nav_button("Pets")
        self.btn_adopters = self._nav_button("Adopters")
        self.btn_adoptions = self._nav_button("Adoptions")
        self.btn_users = self._nav_button("Users (Admin)")
        self.btn_settings = self._nav_button("Settings")

        self.btn_logout = QPushButton("Logout")
        self.btn_logout.setObjectName("NavButton")
        self.btn_logout.setCursor(Qt.PointingHandCursor)
        self.btn_logout.setStyleSheet("margin-top: 12px;")

        side.addWidget(self.btn_dashboard)
        side.addWidget(self.btn_pets)
        side.addWidget(self.btn_adopters)
        side.addWidget(self.btn_adoptions)
        side.addWidget(self.btn_users)
        side.addWidget(self.btn_settings)
        side.addStretch(1)
        side.addWidget(self.btn_logout)

        # ---------------- Content ----------------
        content = QFrame()
        content_layout = QVBoxLayout(content)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        self.topbar = QFrame()
        self.topbar.setObjectName("TopBar")
        top = QHBoxLayout(self.topbar)
        top.setContentsMargins(16, 12, 16, 12)

        self.lbl_title = QLabel("Dashboard")
        self.lbl_title.setObjectName("TopBarTitle")

        top.addWidget(self.lbl_title)
        top.addStretch(1)

        content_layout.addWidget(self.topbar)

        self.stack = QStackedWidget()
        content_layout.addWidget(self.stack)

        layout.addWidget(self.sidebar)
        layout.addWidget(content)

        # ---------------- Pages ----------------
        self.page_dashboard = DashboardPage()
        self.page_pets = PetsPage()
        self.page_adopters = AdoptersPage()
        self.page_adoptions = AdoptionsPage()
        self.page_users = UsersPage()
        self.page_settings = SettingsPage()

        self.stack.addWidget(self.page_dashboard)  # 0
        self.stack.addWidget(self.page_pets)       # 1
        self.stack.addWidget(self.page_adopters)   # 2
        self.stack.addWidget(self.page_adoptions)  # 3
        self.stack.addWidget(self.page_users)      # 4
        self.stack.addWidget(self.page_settings)   # 5

        # ---------------- Controllers ----------------
        self.dashboard_controller = DashboardController(self.page_dashboard)
        self.pets_controller = PetsController(self.page_pets, self.current_user)
        self.adopters_controller = AdoptersController(self.page_adopters, self.current_user)
        self.adoptions_controller = AdoptionsController(self.page_adoptions, self.current_user)

        self.users_controller = None
        if self.current_user.role != Role.ADMIN:
            self.btn_users.setEnabled(False)
            self.btn_users.setToolTip("Admins only")
        else:
            self.users_controller = UsersController(self.page_users, self.current_user)

        # ---------------- Navigation ----------------
        self.btn_dashboard.clicked.connect(lambda: self.navigate(0, "Dashboard", self.btn_dashboard))
        self.btn_pets.clicked.connect(lambda: self.navigate(1, "Pets", self.btn_pets))
        self.btn_adopters.clicked.connect(lambda: self.navigate(2, "Adopters", self.btn_adopters))
        self.btn_adoptions.clicked.connect(lambda: self.navigate(3, "Adoptions", self.btn_adoptions))
        self.btn_users.clicked.connect(lambda: self.navigate(4, "Users", self.btn_users))
        self.btn_settings.clicked.connect(lambda: self.navigate(5, "Settings", self.btn_settings))
        self.btn_logout.clicked.connect(self.logout)

        # Start on Dashboard
        self.navigate(0, "Dashboard", self.btn_dashboard)

    def _nav_button(self, text: str) -> QPushButton:
        btn = QPushButton(text)
        btn.setObjectName("NavButton")
        btn.setCursor(Qt.PointingHandCursor)
        btn.setProperty("active", False)
        return btn

    def _set_active(self, active_btn: QPushButton):
        for b in [
            self.btn_dashboard, self.btn_pets, self.btn_adopters,
            self.btn_adoptions, self.btn_users, self.btn_settings
        ]:
            b.setProperty("active", b is active_btn)
            b.style().unpolish(b)
            b.style().polish(b)

    def navigate(self, index: int, title: str, btn: QPushButton):
        if btn == self.btn_users and self.current_user.role != Role.ADMIN:
            QMessageBox.warning(self, "Access denied", "This section is for Admin only.")
            return

        self._set_active(btn)
        self.lbl_title.setText(title)
        self.stack.setCurrentIndex(index)

        # Refresh on navigation
        if index == 0:
            self.dashboard_controller.load()
        elif index == 1:
            self.pets_controller.load()
        elif index == 2:
            self.adopters_controller.load()
        elif index == 3:
            self.adoptions_controller.load()
        elif index == 4 and self.current_user.role == Role.ADMIN and self.users_controller:
            self.users_controller.load()

    def logout(self):
        if QMessageBox.question(self, "Logout", "Do you want to logout?") != QMessageBox.StandardButton.Yes:
            return

        from ui.login_window import LoginWindow
        from controllers.auth_controller import AuthController

        login = LoginWindow()
        login.controller = AuthController(login)  # ✅ keep controller alive
        login.show()

        self.close()
