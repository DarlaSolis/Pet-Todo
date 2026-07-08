"""
Endpoints relacionados al estado de la mascota.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core import pet_logic
from app.core.seed import ensure_default_user_and_pet
from app.models.models import Pet
from app.schemas.schemas import PetOut

router = APIRouter(prefix="/pet", tags=["pet"])

DEFAULT_USER_ID = 1


@router.get("/status", response_model=PetOut)
def get_pet_status(db: Session = Depends(get_db)):
    """
    Devuelve el estado actual de la mascota.
    Aplica decadencia de felicidad si han pasado 5+ horas sin interacción.
    """
    pet = db.query(Pet).filter(Pet.user_id == DEFAULT_USER_ID).first()
    if not pet:
        ensure_default_user_and_pet(db)
        pet = db.query(Pet).filter(Pet.user_id == DEFAULT_USER_ID).first()

    decayed = pet_logic.apply_decay_if_inactive(db, pet)
    if decayed:
        db.commit()
        db.refresh(pet)

    tasks_completed_today = pet_logic.count_tasks_completed_today(db, DEFAULT_USER_ID)
    mood = pet_logic.get_mood(pet.happiness_level, tasks_completed_today)

    return PetOut(
        id=pet.id,
        name=pet.name,
        happiness_level=pet.happiness_level,
        last_interaction_at=pet.last_interaction_at,
        mood=mood,
    )