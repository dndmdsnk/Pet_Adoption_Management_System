from sqlalchemy import Column, Integer, String, DateTime, func
from data.db import Base

class Adopter(Base):
    __tablename__ = "adopters"

    id = Column(Integer, primary_key=True)
    full_name = Column(String(120), nullable=False)
    phone = Column(String(30), nullable=True)
    email = Column(String(120), nullable=True)
    address = Column(String(255), nullable=True)
    eligibility_status = Column(String(30), nullable=False, default="Pending")
    notes = Column(String(255), nullable=True)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
