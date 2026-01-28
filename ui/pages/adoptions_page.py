from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QGroupBox,
    QLineEdit,
    QLabel,
    QAbstractItemView
)
from PySide6.QtCore import Qt


class AdoptionsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # --- Actions ---
        actions_box = QGroupBox("Adoption Requests")
        actions = QHBoxLayout(actions_box)

        self.btn_request = QPushButton("New Request")
        self.btn_approve = QPushButton("Approve")
        self.btn_reject = QPushButton("Reject")
        self.btn_complete = QPushButton("Complete")
        self.btn_refresh = QPushButton("Refresh")

        for b in (self.btn_request, self.btn_approve, self.btn_reject, self.btn_complete, self.btn_refresh):
            b.setCursor(Qt.PointingHandCursor)

        actions.addWidget(self.btn_request)
        actions.addWidget(self.btn_approve)
        actions.addWidget(self.btn_reject)
        actions.addWidget(self.btn_complete)
        actions.addStretch(1)

        actions.addWidget(QLabel("Agreement Ref:"))
        self.txt_agreement_ref = QLineEdit()
        self.txt_agreement_ref.setPlaceholderText("Optional reference")
        self.txt_agreement_ref.setFixedWidth(220)
        actions.addWidget(self.txt_agreement_ref)

        actions.addWidget(self.btn_refresh)

        # --- Table ---
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels([
            "ID",
            "Pet ID",
            "Adopter ID",
            "Pet",
            "Adopter",
            "Status",
            "Adoption Date"
        ])

        # ✅ Correct PySide6 enums
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setAlternatingRowColors(True)

        layout.addWidget(actions_box)
        layout.addWidget(self.table)

    def populate(self, adoptions):
        self.table.setRowCount(len(adoptions))

        for row, a in enumerate(adoptions):
            self.table.setItem(row, 0, QTableWidgetItem(str(a.id)))
            self.table.setItem(row, 1, QTableWidgetItem(str(a.pet_id)))
            self.table.setItem(row, 2, QTableWidgetItem(str(a.adopter_id)))
            self.table.setItem(row, 3, QTableWidgetItem(getattr(a.pet, "name", "") or ""))
            self.table.setItem(row, 4, QTableWidgetItem(getattr(a.adopter, "full_name", "") or ""))
            self.table.setItem(row, 5, QTableWidgetItem(a.status))
            self.table.setItem(row, 6, QTableWidgetItem("" if not a.adoption_date else str(a.adoption_date)))

        self.table.resizeColumnsToContents()
