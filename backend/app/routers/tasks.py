"""
Endpoints relacionados a las tareas (to-do list).

Como por ahora no hay login, todas las tareas se asocian al
"usuario por defecto" (id=1), que se crea automáticamente al
arrancar la app (ver app/core/seed.py).
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core import pet_logic
from app.core.seed import ensure_default_user_and_pet
from app.models.models import Task, TaskLog, Pet
from app.schemas.schemas import TaskCreate, TaskOut, TaskCompleteResponse, PetOut

router = APIRouter(prefix="/tasks", tags=["tasks"])

DEFAULT_USER_ID = 1


def _build_task_out(task: Task, completed_today: bool) -> TaskOut:
    return TaskOut(
        id=task.id,
        title=task.title,
        frequency=task.frequency,
        interval_days=task.interval_days,
        points_reward=task.points_reward,
        is_active=task.is_active,
        completed_today=completed_today,
    )


def _build_pet_out(pet: Pet, mood: str) -> PetOut:
    return PetOut(
        id=pet.id,
        name=pet.name,
        happiness_level=pet.happiness_level,
        last_interaction_at=pet.last_interaction_at,
        mood=mood,
    )


@router.get("", response_model=list[TaskOut])
def list_tasks(db: Session = Depends(get_db)):
    """Devuelve todas las tareas activas del usuario, indicando si ya se completaron."""
    tasks = db.query(Task).filter(
        Task.user_id == DEFAULT_USER_ID,
        Task.is_active == True
    ).all()

    result = []
    for task in tasks:
        completed = pet_logic.was_completed_in_current_period(db, task)
        result.append(_build_task_out(task, completed))

    return result


@router.post("", response_model=TaskOut, status_code=201)
def create_task(task_in: TaskCreate, db: Session = Depends(get_db)):
    """Crea una nueva tarea para el usuario."""
    task = Task(user_id=DEFAULT_USER_ID, **task_in.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return _build_task_out(task, completed_today=False)


@router.post("/{task_id}/complete", response_model=TaskCompleteResponse)
def complete_task(task_id: int, db: Session = Depends(get_db)):
    """
    Marca una tarea como completada:
    1. Verifica que exista y no se haya completado ya en este período.
    2. Crea el TaskLog.
    3. Le da puntos de felicidad a la mascota.
    """
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == DEFAULT_USER_ID
    ).first()
    if not task:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    if pet_logic.was_completed_in_current_period(db, task):
        raise HTTPException(
            status_code=400,
            detail="Esta tarea ya fue completada en su período actual"
        )

    log = TaskLog(task_id=task.id)
    db.add(log)

    pet = db.query(Pet).filter(Pet.user_id == DEFAULT_USER_ID).first()
    if not pet:
        ensure_default_user_and_pet(db)
        pet = db.query(Pet).filter(Pet.user_id == DEFAULT_USER_ID).first()

    pet_logic.apply_completion_reward(db, pet, task.points_reward)

    db.commit()
    db.refresh(task)
    db.refresh(pet)

    tasks_completed_today = pet_logic.count_tasks_completed_today(db, DEFAULT_USER_ID)
    mood = pet_logic.get_mood(pet.happiness_level, tasks_completed_today)

    return TaskCompleteResponse(
        task=_build_task_out(task, completed_today=True),
        pet=_build_pet_out(pet, mood),
        tasks_completed_today=tasks_completed_today,
    )


@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Desactiva una tarea (no la borra físicamente, para no perder el historial)."""
    task = db.query(Task).filter(
        Task.id == task_id,
        Task.user_id == DEFAULT_USER_ID
    ).first()
    if not task:
        raise HTTPException(status_code=404, detail="Tarea no encontrada")

    task.is_active = False
    db.commit()