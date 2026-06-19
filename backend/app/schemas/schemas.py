"""
Schemas de Pydantic: definen qué forma tienen los datos que entran
y salen de la API (separados de los modelos de base de datos a propósito,
es buena práctica no mezclar ambas cosas).
"""

from datetime import datetime, date
from typing import Optional, List
from pydantic import BaseModel, ConfigDict

from app.models.models import FrequencyType


# ---------- Task ----------

class TaskCreate(BaseModel):
    title: str
    frequency: FrequencyType = FrequencyType.DIARIA
    interval_days: Optional[int] = None
    points_reward: int = 1


class TaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    frequency: FrequencyType
    interval_days: Optional[int]
    points_reward: int
    is_active: bool
    completed_today: bool = False  # se calcula al vuelo, no viene de la DB directo


# ---------- Pet ----------

class PetOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    happiness_level: int
    last_interaction_at: datetime
    mood: str  # "triste", "neutral", "feliz", "eufórico" -- calculado


# ---------- Task completion response ----------

class TaskCompleteResponse(BaseModel):
    task: TaskOut
    pet: PetOut
    tasks_completed_today: int