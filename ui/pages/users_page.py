from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QGroupBox,
    QAbstractItemView
)
from PySide6.QtCore import Qt


class UsersPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # --- Action Buttons ---
        actions_box = QGroupBox("User Management (Admin)")
        actions_layout = QHBoxLayout(actions_box)

        self.btn_add = QPushButton("Add User")
        self.btn_delete = QPushButton("Delete User")
        self.btn_refresh = QPushButton("Refresh")

        for btn in (self.btn_add, self.btn_delete, self.btn_refresh):
            btn.setCursor(Qt.PointingHandCursor)

        actions_layout.addWidget(self.btn_add)
        actions_layout.addWidget(self.btn_delete)
        actions_layout.addStretch()
        actions_layout.addWidget(self.btn_refresh)

        # --- Table ---
        self.table = QTableWidget(0, 4)
        self.table.setHorizontalHeaderLabels([
            "ID",
            "Username",
            "Role",
            "Created"
        ])

        # ✅ Correct PySide6 enums
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setAlternatingRowColors(True)

        layout.addWidget(actions_box)
        layout.addWidget(self.table)

    def populate(self, users):
        self.table.setRowCount(len(users))

        for row, u in enumerate(users):
            self.table.setItem(row, 0, QTableWidgetItem(str(u.id)))
            self.table.setItem(row, 1, QTableWidgetItem(u.username))
            self.table.setItem(row, 2, QTableWidgetItem(u.role.value))
            self.table.setItem(row, 3, QTableWidgetItem("" if not u.created_at else str(u.created_at)))

        self.table.resizeColumnsToContents()
