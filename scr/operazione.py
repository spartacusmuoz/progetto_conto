from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Operazione(Base):
    __tablename__ = "operazioni"

    id = Column(Integer, primary_key=True)
    conto_id = Column(Integer, ForeignKey("conti_correnti.id"))
    tempo = Column(DateTime, default=datetime.now)
    descrizione = Column(String)
    importo = Column(Float)

    conto = relationship("ContoCorrente", back_populates="operazioni")

    @staticmethod
    def versamento(conto, importo):
        conto.saldo += importo
        return Operazione(conto=conto, descrizione="Versamento", importo=importo)

    @staticmethod
    def prelievo(conto, importo):
        if conto.saldo >= importo:
            conto.saldo -= importo
            return Operazione(conto=conto, descrizione="Prelievo", importo=-importo)
        else:
            raise ValueError("Saldo insufficiente")

    @staticmethod
    def saldo(conto):
        return conto.saldo

    @staticmethod
    def verifica_disponibilita(conto, importo):
        return conto.saldo >= importo

