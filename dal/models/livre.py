from .base import Base
from sqlalchemy import Column, Integer, String, Date, DECIMAL, ForeignKey
from sqlalchemy.orm import relationship

class Livre(Base):
    __tablename__ = "livres"

    livre_id = Column(Integer, primary_key=True, autoincrement=True)
    titre = Column(String(200), nullable=False)
    date_sortie = Column(Date)
    prix = Column(DECIMAL(10,2))

    # Relation One to Many avec Auteurs
    auteur_id = Column(Integer, ForeignKey("auteurs.auteur_id"), nullable=False)
    auteur = relationship("Auteur", back_populates="livres")

    # Relation One to One with Détails Livre
    detail = relationship("DetailLivre", back_populates="livre", uselist=False, cascade="all, delete-orphan")

    # Relation Many to Many avec Genres
    genres = relationship("Genre", secondary="livres_genres", back_populates="livres")