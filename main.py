from scr.database import Base, engine, Session
from scr.cliente import Cliente
from scr.conto_corrente import ContoCorrente
from scr.operazione import Operazione

# Creiamo le tabelle
Base.metadata.create_all(engine)
session = Session()

# Creiamo un cliente e il suo conto
cliente1 = Cliente(nome="Mario", cognome="Rossi")
session.add(cliente1)
session.commit()

conto1 = ContoCorrente(cliente_id=cliente1.id, saldo=1000)
session.add(conto1)
session.commit()

# Eseguiamo operazioni
op1 = Operazione.versamento(conto1, 200)
op2 = Operazione.prelievo(conto1, 150)

session.add(op1)
session.add(op2)
session.commit()

print(f"Saldo finale: {Operazione.saldo(conto1)} €")
for op in conto1.operazioni:
    print(f"{op.tempo} - {op.descrizione} - {op.importo} €")
