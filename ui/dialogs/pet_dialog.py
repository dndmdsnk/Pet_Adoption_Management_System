import os

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QComboBox,
    QPushButton, QFileDialog
)
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt

from utils.enums import Species, PetStatus
from utils.file_utils import copy_pet_image


class PetDialog(QDialog):
    def __init__(self, parent=None, pet=None):
        super().__init__(parent)
        self.setWindowTitle("Pet")
        self.setMinimumWidth(560)

        self.pet = pet
        self.image_path = getattr(pet, "image_path", None) if pet else None
        self._picked_new_image = None  # if user selects a new image

        layout = QVBoxLayout(self)

        # --- Fields ---
        row1 = QHBoxLayout()
        row1.addWidget(QLabel("Name"))
        self.txt_name = QLineEdit()
        row1.addWidget(self.txt_name)
        layout.addLayout(row1)

        row2 = QHBoxLayout()
        row2.addWidget(QLabel("Species"))
        self.cmb_species = QComboBox()
        self.cmb_species.addItems([s.value for s in Species])
        row2.addWidget(self.cmb_species)

        row2.addWidget(QLabel("Status"))
        self.cmb_status = QComboBox()
        self.cmb_status.addItems([s.value for s in PetStatus])
        row2.addWidget(self.cmb_status)
        layout.addLayout(row2)

        row3 = QHBoxLayout()
        row3.addWidget(QLabel("Breed"))
        self.txt_breed = QLineEdit()
        row3.addWidget(self.txt_breed)

        row3.addWidget(QLabel("Age"))
        self.txt_age = QLineEdit()
        self.txt_age.setPlaceholderText("Years")
        self.txt_age.setFixedWidth(80)
        row3.addWidget(self.txt_age)

        row3.addWidget(QLabel("Gender"))
        self.cmb_gender = QComboBox()
        self.cmb_gender.addItems(["Male", "Female", "Unknown"])
        self.cmb_gender.setFixedWidth(120)
        row3.addWidget(self.cmb_gender)
        layout.addLayout(row3)

        # --- Image section ---
        img_row = QHBoxLayout()

        self.lbl_preview = QLabel()
        self.lbl_preview.setFixedSize(160, 160)
        self.lbl_preview.setAlignment(Qt.AlignCenter)
        self.lbl_preview.setStyleSheet("border: 1px solid #d1d5db; border-radius: 10px; background: #f9fafb;")
        img_row.addWidget(self.lbl_preview)

        img_btns = QVBoxLayout()
        self.btn_upload = QPushButton("Upload Image")
        self.btn_remove = QPushButton("Remove Image")
        img_btns.addWidget(self.btn_upload)
        img_btns.addWidget(self.btn_remove)
        img_btns.addStretch(1)
        img_row.addLayout(img_btns)

        layout.addLayout(img_row)

        self.btn_upload.clicked.connect(self.pick_image)
        self.btn_remove.clicked.connect(self.remove_image)

        # --- Buttons ---
        btns = QHBoxLayout()
        self.btn_ok = QPushButton("Save")
        self.btn_cancel = QPushButton("Cancel")
        self.btn_ok.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)
        btns.addStretch(1)
        btns.addWidget(self.btn_cancel)
        btns.addWidget(self.btn_ok)
        layout.addLayout(btns)

        # Fill values if edit
        if pet:
            self.txt_name.setText(pet.name or "")
            self.cmb_species.setCurrentText(pet.species.value)
            self.txt_breed.setText(pet.breed or "")
            self.txt_age.setText("" if pet.age_years is None else str(pet.age_years))
            self.cmb_gender.setCurrentText(pet.gender or "Unknown")
            self.cmb_status.setCurrentText(pet.status.value)

        self._refresh_preview()

    def pick_image(self):
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Pet Image",
            "",
            "Images (*.png *.jpg *.jpeg *.bmp *.webp)"
        )
        if not path:
            return
        self._picked_new_image = path
        self._refresh_preview(path)

    def remove_image(self):
        self._picked_new_image = None
        self.image_path = None
        self._refresh_preview()

    def _refresh_preview(self, preview_path=None):
        path = preview_path or self.image_path
        if path and os.path.exists(path):
            pix = QPixmap(path)
            if not pix.isNull():
                self.lbl_preview.setPixmap(pix.scaled(160, 160, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                return
        self.lbl_preview.setText("No Image")

    def save_image_if_needed(self) -> str | None:
        """
        If user picked a new image, copy it into app assets folder and return saved path.
        """
        if not self._picked_new_image:
            return self.image_path

        dest_dir = os.path.join(os.getcwd(), "assets", "pet_images")
        saved = copy_pet_image(self._picked_new_image, dest_dir)
        return saved
