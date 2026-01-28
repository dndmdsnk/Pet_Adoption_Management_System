from enum import Enum

class Role(str, Enum):
    ADMIN = "Admin"
    STAFF = "Staff"

class PetStatus(str, Enum):
    AVAILABLE = "Available"
    RESERVED = "Reserved"
    ADOPTED = "Adopted"

class Species(str, Enum):
    DOG = "Dog"
    CAT = "Cat"
    OTHER = "Other"
