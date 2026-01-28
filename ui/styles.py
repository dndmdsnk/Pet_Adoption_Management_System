APP_STYLESHEET = """
QMainWindow { background: #f6f7fb; }
QFrame#Sidebar { background: #111827; }
QLabel#AppTitle { color: white; font-size: 16px; font-weight: 600; }
QPushButton#NavButton {
    color: #e5e7eb;
    background: transparent;
    border: none;
    text-align: left;
    padding: 10px 12px;
    border-radius: 8px;
}
QPushButton#NavButton:hover { background: rgba(255,255,255,0.08); }
QPushButton#NavButton[active="true"] { background: rgba(255,255,255,0.14); }

QFrame#TopBar { background: white; border-bottom: 1px solid #e5e7eb; }
QLabel#TopBarTitle { font-size: 14px; font-weight: 600; }
QTableWidget { background: white; border: 1px solid #e5e7eb; }
QGroupBox { background: white; border: 1px solid #e5e7eb; border-radius: 10px; margin-top: 10px; }
QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 6px; }
"""
