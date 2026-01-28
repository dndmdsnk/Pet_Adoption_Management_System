from PySide6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QComboBox, QPushButton, QTextEdit

class AdopterDialog(QDialog):
    def __init__(self, parent=None, adopter=None):
        super().__init__(parent)
        self.setWindowTitle("Adopter Details")
        self.setMinimumWidth(450)

        layout = QVBoxLayout(self)

        self.txt_name = QLineEdit()
        self.txt_phone = QLineEdit()
        self.txt_email = QLineEdit()
        self.txt_address = QLineEdit()

        self.cmb_status = QComboBox()
        self.cmb_status.addItems(["Pending", "Verified", "Rejected"])

        self.txt_notes = QTextEdit()
        self.txt_notes.setPlaceholderText("Notes (optional)")

        layout.addWidget(QLabel("Full Name"))
        layout.addWidget(self.txt_name)
        layout.addWidget(QLabel("Phone"))
        layout.addWidget(self.txt_phone)
        layout.addWidget(QLabel("Email"))
        layout.addWidget(self.txt_email)
        layout.addWidget(QLabel("Address"))
        layout.addWidget(self.txt_address)
        layout.addWidget(QLabel("Eligibility Status"))
        layout.addWidget(self.cmb_status)
        layout.addWidget(QLabel("Notes"))
        layout.addWidget(self.txt_notes)

        btns = QHBoxLayout()
        self.btn_ok = QPushButton("Save")
        self.btn_cancel = QPushButton("Cancel")
        self.btn_ok.clicked.connect(self.accept)
        self.btn_cancel.clicked.connect(self.reject)
        btns.addStretch(1)
        btns.addWidget(self.btn_cancel)
        btns.addWidget(self.btn_ok)
        layout.addLayout(btns)

        if adopter:
            self.txt_name.setText(adopter.full_name)
            self.txt_phone.setText(adopter.phone or "")
            self.txt_email.setText(adopter.email or "")
            self.txt_address.setText(adopter.address or "")
            self.cmb_status.setCurrentText(adopter.eligibility_status or "Pending")
            self.txt_notes.setPlainText(adopter.notes or "")
