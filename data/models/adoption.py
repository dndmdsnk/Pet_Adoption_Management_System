from sqlalchemy import Column, Integer, ForeignKey, String, Date, DateTime, func
from sqlalchemy.orm import relationship
from data.db import Base

class Adoption(Base):
    __tablename__ = "adoptions"

    id = Column(Integer, primary_key=True)
    pet_id = Column(Integer, ForeignKey("pets.id"), nullable=False)
    adopter_id = Column(Integer, ForeignKey("adopters.id"), nullable=False)

    status = Column(String(30), nullable=False, default="Requested")
    adoption_date = Column(Date, nullable=True)
    agreement_ref = Column(String(120), nullable=True)

    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    pet = relationship("Pet")
    adopter = relationship("Adopter")
