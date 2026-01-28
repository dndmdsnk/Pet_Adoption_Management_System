from urllib.parse import quote_plus
from pathlib import Path

APP_BASE_DIR = Path(__file__).resolve().parent


DB_USER = "root"
DB_PASSWORD = "23233"   # becomes Pams%4012345
DB_HOST = "localhost"
DB_NAME = "pet_adoption"

SQLALCHEMY_DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}?charset=utf8mb4"
)

APP_NAME = "Pet Adoption Management System"
