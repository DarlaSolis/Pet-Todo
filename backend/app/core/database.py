"""
Configuración de la conexión a MySQL usando SQLAlchemy.

Lee la URL de conexión desde una variable de entorno DATABASE_URL.
Si no existe, usa un valor por defecto pensado para desarrollo local
con Docker (ver docker-compose.yml en la raíz del backend).
"""

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Formato: mysql+pymysql://usuario:password@host:puerto/nombre_db
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "mysql+pymysql://tamagotchi_user:tamagotchi_pass@localhost:3306/tamagotchi_db",
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    """
    Dependency de FastAPI: abre una sesión de base de datos por request
    y la cierra automáticamente al terminar, incluso si hay un error.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()