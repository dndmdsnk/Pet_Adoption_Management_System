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


class AdoptersPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # --- Action Buttons ---
        actions_box = QGroupBox("Adopter Management")
        actions_layout = QHBoxLayout(actions_box)

        self.btn_add = QPushButton("Add")
        self.btn_edit = QPushButton("Edit")
        self.btn_delete = QPushButton("Delete")
        self.btn_refresh = QPushButton("Refresh")

        for btn in (self.btn_add, self.btn_edit, self.btn_delete, self.btn_refresh):
            btn.setCursor(Qt.PointingHandCursor)

        actions_layout.addWidget(self.btn_add)
        actions_layout.addWidget(self.btn_edit)
        actions_layout.addWidget(self.btn_delete)
        actions_layout.addStretch()
        actions_layout.addWidget(self.btn_refresh)

        # --- Table ---
        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels([
            "ID",
            "Full Name",
            "Phone",
            "Email",
            "Eligibility",
            "Notes"
        ])

        # ✅ Correct PySide6 enums
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setAlternatingRowColors(True)

        layout.addWidget(actions_box)
        layout.addWidget(self.table)

    def populate(self, adopters):
        self.table.setRowCount(len(adopters))

        for row, a in enumerate(adopters):
            self.table.setItem(row, 0, QTableWidgetItem(str(a.id)))
            self.table.setItem(row, 1, QTableWidgetItem(a.full_name))
            self.table.setItem(row, 2, QTableWidgetItem(a.phone or ""))
            self.table.setItem(row, 3, QTableWidgetItem(a.email or ""))
            self.table.setItem(row, 4, QTableWidgetItem(a.eligibility_status or ""))
            self.table.setItem(row, 5, QTableWidgetItem(a.notes or ""))

        self.table.resizeColumnsToContents()
