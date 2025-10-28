import unittest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from scr.database import Base
from scr.cliente import Cliente
from scr.conto_corrente import ContoCorrente
from scr.operazione import Operazione

class TestOperazioni(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Creiamo un database SQLite in memoria per test
        cls.engine = create_engine("sqlite:///:memory:", echo=False)
        Base.metadata.create_all(cls.engine)
        cls.Session = sessionmaker(bind=cls.engine)

    def setUp(self):
        # Ogni test parte con una session pulita
        self.session = self.Session()
        # Creiamo un cliente e un conto
        self.cliente = Cliente(nome="Test", cognome="Utente")
        self.session.add(self.cliente)
        self.session.commit()

        self.conto = ContoCorrente(cliente_id=self.cliente.id, saldo=1000)
        self.session.add(self.conto)
        self.session.commit()

    def tearDown(self):
        # Chiudiamo la sessione e puliamo database in memoria
        self.session.close()

    def test_versamento(self):
        op = Operazione.versamento(self.conto, 200)
        self.session.add(op)
        self.session.commit()
        self.assertEqual(self.conto.saldo, 1200)

    def test_prelievo_successo(self):
        op = Operazione.prelievo(self.conto, 300)
        self.session.add(op)
        self.session.commit()
        self.assertEqual(self.conto.saldo, 700)

    def test_prelievo_insufficiente(self):
        with self.assertRaises(ValueError):
            Operazione.prelievo(self.conto, 2000)

    def test_saldo(self):
        saldo_attuale = Operazione.saldo(self.conto)
        self.assertEqual(saldo_attuale, 1000)

    def test_verifica_disponibilita_true(self):
        self.assertTrue(Operazione.verifica_disponibilita(self.conto, 500))

    def test_verifica_disponibilita_false(self):
        self.assertFalse(Operazione.verifica_disponibilita(self.conto, 2000))

if __name__ == "__main__":
    unittest.main()
