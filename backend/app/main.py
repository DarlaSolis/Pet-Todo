"""
Punto de entrada de la API.

Para correrlo en desarrollo:
    uvicorn app.main:app --reload

Documentación interactiva automática disponible en:
    http://localhost:8000/docs
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import Base, engine, SessionLocal
from app.core.seed import ensure_default_user_and_pet
from app.routers import tasks, pet

# Crea las tablas en MySQL si no existen todavía.
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Tamagotchi To-Do API")

# Permite que React (en otro puerto) le hable a esta API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # en producción esto se restringe al dominio real
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(tasks.router)
app.include_router(pet.router)


@app.on_event("startup")
def on_startup():
    db = SessionLocal()
    try:
        ensure_default_user_and_pet(db)
    finally:
        db.close()


@app.get("/")
def root():
    return {"status": "ok", "message": "Tamagotchi To-Do API corriendo"}