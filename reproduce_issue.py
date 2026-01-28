from PySide6.QtCore import QObject, Signal
import sys
import gc

# 1. Mock the Window and Button
class MockButton(QObject):
    clicked = Signal()

class MockWindow:
    def __init__(self):
        self.btn_login = MockButton()
        # Mock other needed attributes to avoid AttributeError in on_login
        self.txt_username = type('obj', (object,), {'text': lambda: 'admin'})()
        self.txt_password = type('obj', (object,), {'text': lambda: 'admin'})()
        self.close = lambda: None

# 2. Mock the AuthService to avoid DB dependency
class MockAuthService:
    def authenticate(self, u, p):
        print(f"Authenticate called with {u}, {p}")
        return "User"

# 3. The Controller (Copied logic)
class AuthController:
    def __init__(self, login_window):
        self.login_window = login_window
        self.service = MockAuthService()
        self.login_window.btn_login.clicked.connect(self.on_login)
        print("AuthController initialized and connected")

    def on_login(self):
        print("Login clicked! (Controller method called)")

def main():
    print("--- Starting Reproduction ---")
    login = MockWindow()
    
    # ISSUE: AuthController is not assigned to a variable
    AuthController(login)
    
    # Force Garbage Collection to simulate what happens immediately
    gc.collect() 
    
    print("Emitting click signal...")
    login.btn_login.clicked.emit()
    print("--- Finished ---")

if __name__ == "__main__":
    main()
