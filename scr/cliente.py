from sqlalchemy import Column, Integer, String
from .database import Base

class Cliente(Base):
    __tablename__ = "clienti"

    id = Column(Integer, primary_key=True)
    nome = Column(String, nullable=False)
    cognome = Column(String, nullable=False)

    def __repr__(self):
        return f"<Cliente(id={self.id}, nome={self.nome}, cognome={self.cognome})>"
