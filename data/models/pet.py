from sqlalchemy import Column, Integer, String, Enum, DateTime, func
from data.db import Base
from utils.enums import PetStatus, Species

class Pet(Base):
    __tablename__ = "pets"

    id = Column(Integer, primary_key=True)
    name = Column(String(80), nullable=False)
    species = Column(Enum(Species), nullable=False, default=Species.DOG)
    breed = Column(String(80), nullable=True)
    age_years = Column(Integer, nullable=True)
    gender = Column(String(20), nullable=True)
    status = Column(Enum(PetStatus), nullable=False, default=PetStatus.AVAILABLE)
    image_path = Column(String(255), nullable=True)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
