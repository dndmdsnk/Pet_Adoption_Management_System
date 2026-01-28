from sqlalchemy import Column, Integer, String, DateTime, func
from data.db import Base

class Log(Base):
    __tablename__ = "logs"

    id = Column(Integer, primary_key=True)
    actor = Column(String(80), nullable=True)
    action = Column(String(255), nullable=False)
    created_at = Column(DateTime, server_default=func.now())
