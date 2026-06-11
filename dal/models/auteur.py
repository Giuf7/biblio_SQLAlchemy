from .base import Base
from sqlalchemy import Column, Integer, Text, String, DECIMAL, Boolean, ForeignKey
from sqlalchemy.orm import relationship

class Auteur(Base):
    __tablename__ = "auteurs"

    auteur_id = Column(Integer, primary_key=True, autoincrement=True)
    nom = Column(String(100), nullable=False)
    pays = Column(String(100))

    # Relation One to Many avec Livres
    livres = relationship("Livre", back_populates="auteur")
