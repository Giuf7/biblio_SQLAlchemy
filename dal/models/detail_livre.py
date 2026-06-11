from .base import Base
from sqlalchemy import Column, Integer, ForeignKey, Text
from sqlalchemy.orm import relationship

class DetailLivre(Base):
    __tablename__ = "details_livres"

    resume = Column(Text)
    nb_page = Column(Integer)
    note = Column(Integer)

    # Relation One to One avec livre

    livre_id = Column(Integer, ForeignKey("livres.livre_id"), primary_key=True)
    livre = relationship("Livre", back_populates="detail")

