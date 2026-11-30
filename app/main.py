from typing import List
from fastapi import FastAPI, Depends
from pydantic import BaseModel, ConfigDict
from sqlalchemy.orm import Session

from app.db.database import engine, get_db
from app.models import producto as models

# Paso 4 — Crea la tabla productos en PostgreSQL al arrancar
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Stickers - Clase 3",
    description="API de e-commerce conectada a PostgreSQL (Ley 24.240)"
)

class ProductoCreate(BaseModel):
    nombre: str
    precio_final: float
    cuotas_cantidad: int
    cuotas_valor: float
    garantia_meses: int
    stock: int

class ProductoResponse(ProductoCreate):
    id: int
    model_config = ConfigDict(from_attributes=True)

@app.get("/")
def raiz():
    return {
        "mensaje": "API de Stickers conectada a PostgreSQL",
        "docs": "/docs"
    }

# Paso 5 — Endpoint GET leyendo de PostgreSQL
@app.get("/productos", response_model=List[ProductoResponse])
def listar_productos(db: Session = Depends(get_db)):
    return db.query(models.Producto).all()

# Paso 5 — Endpoint POST guardando en PostgreSQL
@app.post("/productos", response_model=ProductoResponse, status_code=201)
def crear_producto(producto: ProductoCreate, db: Session = Depends(get_db)):
    nuevo_producto = models.Producto(**producto.model_dump())
    db.add(nuevo_producto)
    db.commit()
    db.refresh(nuevo_producto)
    return nuevo_producto