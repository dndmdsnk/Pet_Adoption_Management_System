import os
from pathlib import Path

from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QTableWidget, QTableWidgetItem,
    QGroupBox, QAbstractItemView, QLabel, QLineEdit, QComboBox, QSpinBox, QFrame
)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

from config import APP_BASE_DIR


class PetsPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        # ---------------- Filters ----------------
        filter_box = QGroupBox("Search & Filter")
        f = QHBoxLayout(filter_box)

        f.addWidget(QLabel("Keyword:"))
        self.txt_keyword = QLineEdit()
        self.txt_keyword.setPlaceholderText("Search name or breed...")
        self.txt_keyword.setClearButtonEnabled(True)
        self.txt_keyword.setFixedWidth(220)
        f.addWidget(self.txt_keyword)

        f.addWidget(QLabel("Species:"))
        self.cmb_species = QComboBox()
        self.cmb_species.addItems(["All", "Dog", "Cat", "Other"])
        self.cmb_species.setFixedWidth(120)
        f.addWidget(self.cmb_species)

        f.addWidget(QLabel("Status:"))
        self.cmb_status = QComboBox()
        self.cmb_status.addItems(["All", "Available", "Reserved", "Adopted"])
        self.cmb_status.setFixedWidth(130)
        f.addWidget(self.cmb_status)

        f.addWidget(QLabel("Age Min:"))
        self.sp_age_min = QSpinBox()
        self.sp_age_min.setRange(0, 50)
        self.sp_age_min.setFixedWidth(70)
        f.addWidget(self.sp_age_min)

        f.addWidget(QLabel("Age Max:"))
        self.sp_age_max = QSpinBox()
        self.sp_age_max.setRange(0, 50)
        self.sp_age_max.setValue(50)
        self.sp_age_max.setFixedWidth(70)
        f.addWidget(self.sp_age_max)

        self.btn_search = QPushButton("Search")
        self.btn_clear = QPushButton("Clear")
        for b in (self.btn_search, self.btn_clear):
            b.setCursor(Qt.PointingHandCursor)

        f.addStretch(1)
        f.addWidget(self.btn_search)
        f.addWidget(self.btn_clear)

        # ---------------- Actions ----------------
        actions_box = QGroupBox("Pet Management")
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

        # ---------------- Main Content Row ----------------
        main_row = QHBoxLayout()
        main_row.setSpacing(12)

        # --- Table (left) ---
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels([
            "ID", "Name", "Species", "Breed", "Age", "Gender", "Status"
        ])
        self.table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.table.setAlternatingRowColors(True)

        main_row.addWidget(self.table, 3)

        # --- Preview Panel (right) ---
        self.preview = QFrame()
        self.preview.setObjectName("PetPreviewPanel")
        self.preview.setStyleSheet("""
            QFrame#PetPreviewPanel {
                background: white;
                border: 1px solid #e5e7eb;
                border-radius: 14px;
            }
        """)
        self.preview.setMinimumWidth(280)

        p = QVBoxLayout(self.preview)
        p.setContentsMargins(14, 14, 14, 14)
        p.setSpacing(10)

        self.lbl_img = QLabel("No Image")
        self.lbl_img.setFixedSize(250, 250)
        self.lbl_img.setAlignment(Qt.AlignCenter)
        self.lbl_img.setStyleSheet("border: 1px solid #d1d5db; border-radius: 12px; background: #f9fafb;")
        p.addWidget(self.lbl_img, alignment=Qt.AlignHCenter)

        self.lbl_name = QLabel("Select a pet")
        self.lbl_name.setStyleSheet("font-size: 16px; font-weight: 800;")
        p.addWidget(self.lbl_name)

        self.lbl_meta = QLabel("")
        self.lbl_meta.setStyleSheet("color: #6b7280;")
        self.lbl_meta.setWordWrap(True)
        p.addWidget(self.lbl_meta)

        p.addStretch(1)

        main_row.addWidget(self.preview, 1)

        # ---------------- Layout add ----------------
        layout.addWidget(filter_box)
        layout.addWidget(actions_box)
        layout.addLayout(main_row)

        # keep pets list for preview lookup
        self._pets_cache = []

    def populate(self, pets):
        self._pets_cache = list(pets)

        self.table.setRowCount(len(pets))
        for row, pet in enumerate(pets):
            self.table.setItem(row, 0, QTableWidgetItem(str(pet.id)))
            self.table.setItem(row, 1, QTableWidgetItem(pet.name))
            self.table.setItem(row, 2, QTableWidgetItem(pet.species.value))
            self.table.setItem(row, 3, QTableWidgetItem(pet.breed or ""))
            self.table.setItem(row, 4, QTableWidgetItem("" if pet.age_years is None else str(pet.age_years)))
            self.table.setItem(row, 5, QTableWidgetItem(pet.gender or ""))
            self.table.setItem(row, 6, QTableWidgetItem(pet.status.value))

        self.table.resizeColumnsToContents()

        # auto preview first item if exists
        if pets:
            self.table.selectRow(0)
            self.show_preview(pets[0])
        else:
            self.clear_preview()

    def reset_filters(self):
        self.txt_keyword.setText("")
        self.cmb_species.setCurrentIndex(0)
        self.cmb_status.setCurrentIndex(0)
        self.sp_age_min.setValue(0)
        self.sp_age_max.setValue(50)

    def _resolve_image_path(self, path: str | None) -> str | None:
        if not path:
            return None
        p = Path(path)
        if p.is_absolute():
            return str(p)
        return str(APP_BASE_DIR / p)

    def clear_preview(self):
        self.lbl_img.setPixmap(QPixmap())
        self.lbl_img.setText("No Image")
        self.lbl_name.setText("Select a pet")
        self.lbl_meta.setText("")

    def show_preview(self, pet):
        # title
        self.lbl_name.setText(f"{pet.name}  (#{pet.id})")

        # meta info
        meta = [
            f"Species: {pet.species.value}",
            f"Breed: {pet.breed or '—'}",
            f"Age: {pet.age_years if pet.age_years is not None else '—'}",
            f"Gender: {pet.gender or '—'}",
            f"Status: {pet.status.value}",
        ]
        self.lbl_meta.setText("\n".join(meta))

        # image
        img_path = self._resolve_image_path(getattr(pet, "image_path", None))
        if img_path and os.path.exists(img_path):
            pix = QPixmap(img_path)
            if not pix.isNull():
                self.lbl_img.setText("")
                self.lbl_img.setPixmap(pix.scaled(250, 250, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                return

        self.lbl_img.setPixmap(QPixmap())
        self.lbl_img.setText("No Image")
