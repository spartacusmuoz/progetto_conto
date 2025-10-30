from sqlalchemy import Column, Integer, Float, ForeignKey, String, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class ContoCorrente(Base):
    __tablename__ = "conti_correnti"

    id = Column(Integer, primary_key=True)
    cliente_id = Column(Integer, ForeignKey("clienti.id"))
    saldo = Column(Float, default=0.0)

    operazioni = relationship("Operazione", back_populates="conto")

    def __repr__(self):
        return f"<ContoCorrente(id={self.id}, saldo={self.saldo})>"
