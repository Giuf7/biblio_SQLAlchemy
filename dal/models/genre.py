from .base import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship

class Genre(Base):
    __tablename__ = "genres"

    genre_id = Column(Integer, primary_key=True, autoincrement=True)
    nom = Column(String(100), nullable=False)

    # Relation Many to Many avec Livres
    livres = relationship("Livre", secondary="livres_genres", back_populates="genres")