from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Creiamo il database SQLite locale
engine = create_engine("sqlite:///banca.db", echo=False)
Session = sessionmaker(bind=engine)
Base = declarative_base()
