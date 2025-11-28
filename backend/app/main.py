# backend/app/main.py

from fastapi import FastAPI, APIRouter
from app.db.session import engine, Base
from app.routers import apartments, reservations

# Crear la app principal
app = FastAPI()

# Crear tablas en la base de datos
Base.metadata.create_all(bind=engine)

# Routers existentes
app.include_router(apartments.router, prefix="/apartments")
app.include_router(reservations.router, prefix="/reservations")

# Router nuevo para ropa
ropa_router = APIRouter()

@ropa_router.get("/")
def list_ropa():
    return {"message": "Lista de ropa"}

# Registrar router de ropa en la app
app.include_router(ropa_router, prefix="/ropa")

# Ruta raíz
@app.get("/")
def root():
    return {"status": "ok"}
