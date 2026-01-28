from data.session import DBSessionManager
from data.repositories.user_repository import UserRepository
from data.models.user import User
from utils.enums import Role
from utils.security import hash_password, verify_password
from services.log_service import LogService

class AuthService:
    def authenticate(self, username: str, password: str):
        username = (username or "").strip()
        with DBSessionManager() as db:
            repo = UserRepository(db)
            user = repo.get_by_username(username)
            if not user:
                return None
            if not verify_password(password or "", user.password_hash):
                return None
            LogService().write(actor=username, action="Logged in")
            return user

    def seed_default_admin_if_needed(self):
        with DBSessionManager() as db:
            repo = UserRepository(db)
            if repo.get_by_username("admin"):
                return
            repo.add(User(username="admin", password_hash=hash_password("admin123"), role=Role.ADMIN))

    def change_password(self, username: str, new_password: str):
        with DBSessionManager() as db:
            repo = UserRepository(db)
            user = repo.get_by_username(username)
            if not user:
                raise ValueError("User not found.")
            user.password_hash = hash_password(new_password)
        LogService().write(actor=username, action="Changed password")

    def create_user(self, username: str, password: str, role: Role):
        with DBSessionManager() as db:
            repo = UserRepository(db)
            if repo.get_by_username(username):
                raise ValueError("Username already exists.")
            repo.add(User(username=username, password_hash=hash_password(password), role=role))
        LogService().write(actor="system", action=f"Created user: {username} ({role.value})")

    def delete_user(self, username: str):
        with DBSessionManager() as db:
            repo = UserRepository(db)
            user = repo.get_by_username(username)
            if not user:
                return
            repo.delete(user)
        LogService().write(actor="system", action=f"Deleted user: {username}")

    def list_users(self):
        with DBSessionManager() as db:
            return UserRepository(db).get_all()
