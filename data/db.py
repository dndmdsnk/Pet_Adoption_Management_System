from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from config import SQLALCHEMY_DATABASE_URL

engine = create_engine(SQLALCHEMY_DATABASE_URL, echo=False, future=True)
Base = declarative_base()
