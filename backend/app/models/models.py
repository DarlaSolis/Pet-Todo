"""
Modelos de la base de datos.

Por ahora trabajamos con un solo usuario fijo (sin login), pero dejamos
la tabla Users desde ya para no tener que migrar todo después cuando
quieras agregar autenticación real.
"""

import enum
from datetime import datetime, date

from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    DateTime,
    Date,
    ForeignKey,
    Enum,
)
from sqlalchemy.orm import relationship

from app.core.database import Base


class FrequencyType(str, enum.Enum):
    """Qué tan seguido se espera que se complete una tarea."""
    DIARIA = "diaria"
    SEMANAL = "semanal"
    CADA_N_DIAS = "cada_n_dias"  # usa el campo interval_days


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, default="Usuario")
    email = Column(String(150), unique=True, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    pet = relationship("Pet", back_populates="owner", uselist=False)
    tasks = relationship("Task", back_populates="owner")


class Pet(Base):
    __tablename__ = "pets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String(50), default="Nina")

    # 0 a 100. Empieza neutral en 50.
    happiness_level = Column(Integer, default=50)

    last_interaction_at = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", back_populates="pet")


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)

    title = Column(String(200), nullable=False)
    frequency = Column(Enum(FrequencyType), nullable=False, default=FrequencyType.DIARIA)

    # Solo se usa si frequency == CADA_N_DIAS (ej. sacar la basura cada 2 días)
    interval_days = Column(Integer, nullable=True)

    points_reward = Column(Integer, default=1)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    owner = relationship("User", back_populates="tasks")
    logs = relationship("TaskLog", back_populates="task")


class TaskLog(Base):
    """
    Cada vez que se completa una tarea, se crea un registro aquí.
    Esto nos permite saber si la tarea YA se completó hoy (o en el
    período correspondiente) sin tener que borrar/resetear nada.
    """
    __tablename__ = "task_logs"

    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, ForeignKey("tasks.id"), nullable=False)
    completed_at = Column(DateTime, default=datetime.utcnow)
    completed_date = Column(Date, default=date.today)  # para comparar fácil por día

    task = relationship("Task", back_populates="logs")