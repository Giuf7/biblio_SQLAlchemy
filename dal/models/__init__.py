from .base import Base
from .livre import Livre
from .auteur import Auteur
from .detail_livre import DetailLivre
from .genre import Genre

from sqlalchemy import Column, Integer, ForeignKey, Table

livres_genres = Table(
    "livres_genres",
    Base.metadata,
    Column("livre_id", Integer, ForeignKey("livres.livre_id"), primary_key=True),
    Column("genre_id", Integer, ForeignKey("genres.genre_id"), primary_key=True)
)