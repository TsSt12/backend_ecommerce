from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Cambiá TU_CONTRASEÑA por tu clave real de PostgreSQL (puerto 5433)
DATABASE_URL = "postgresql+psycopg://postgres:1234@localhost:5433/ecommerce_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()