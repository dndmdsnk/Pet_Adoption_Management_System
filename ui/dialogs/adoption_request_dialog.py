from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, QPushButton, QCompleter
)
from PySide6.QtCore import Qt


class AdoptionRequestDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("New Adoption Request")
        self.setMinimumWidth(520)

        layout = QVBoxLayout(self)

        # Pet
        layout.addWidget(QLabel("Select Pet (Available)"))
        self.cmb_pet = QComboBox()
        self.cmb_pet.setEditable(True)
        self.cmb_pet.setInsertPolicy(QComboBox.NoInsert)
        self.cmb_pet.setPlaceholderText("Type to search pets...")
        layout.addWidget(self.cmb_pet)

        # Adopter
        layout.addWidget(QLabel("Select Adopter"))
        self.cmb_adopter = QComboBox()
        self.cmb_adopter.setEditable(True)
        self.cmb_adopter.setInsertPolicy(QComboBox.NoInsert)
        self.cmb_adopter.setPlaceholderText("Type to search adopters...")
        layout.addWidget(self.cmb_adopter)

        # Buttons
        btns = QHBoxLayout()
        self.btn_ok = QPushButton("Create Request")
        self.btn_cancel = QPushButton("Cancel")
        self.btn_ok.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)

        btns.addStretch(1)
        btns.addWidget(self.btn_cancel)
        btns.addWidget(self.btn_ok)
        layout.addLayout(btns)

    def _setup_completer(self, combo: QComboBox):
        c = combo.completer()
        if c is None:
            return
        c.setFilterMode(Qt.MatchContains)
        c.setCompletionMode(QCompleter.CompletionMode.PopupCompletion)

    def set_pets(self, pets):
        self.cmb_pet.clear()
        for p in pets:
            display = f"#{p.id}  {p.name} ({p.species.value}) - {p.breed or 'Unknown breed'}"
            self.cmb_pet.addItem(display, p.id)

        self._setup_completer(self.cmb_pet)

    def set_adopters(self, adopters):
        self.cmb_adopter.clear()
        for a in adopters:
            display = f"#{a.id}  {a.full_name} - {a.phone or 'No phone'}"
            self.cmb_adopter.addItem(display, a.id)

        self._setup_completer(self.cmb_adopter)

    def selected_pet_id(self):
        return self.cmb_pet.currentData()

    def selected_adopter_id(self):
        return self.cmb_adopter.currentData()
