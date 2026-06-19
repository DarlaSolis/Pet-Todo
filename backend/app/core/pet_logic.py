"""
Lógica de negocio del "tamagotchi": calcular el mood de la mascota
y si una tarea ya fue completada en su período correspondiente.

Se separa de los routers para que los endpoints sean simples y esta
parte se pueda probar (testear) de forma aislada más adelante.
"""

from datetime import date, datetime, timedelta
from sqlalchemy.orm import Session

from app.models.models import Task, TaskLog, Pet, FrequencyType


def get_mood(happiness_level: int, tasks_completed_today: int) -> str:
    """
    Traduce el nivel de felicidad (0-100) + tareas completadas hoy
    en un estado de ánimo legible para el frontend.

    El frontend usa este string para decidir qué animación mostrar.
    """
    if tasks_completed_today >= 3:
        return "euforico"  # brinca
    if happiness_level <= 20:
        return "triste"  # llora
    if happiness_level < 50:
        return "neutral"
    return "feliz"


def was_completed_in_current_period(db: Session, task: Task) -> bool:
    """
    Revisa si la tarea ya tiene un registro (TaskLog) dentro de su
    período actual:
      - diaria: ¿se completó hoy?
      - semanal: ¿se completó en los últimos 7 días?
      - cada_n_dias: ¿se completó en los últimos N días?
    """
    today = date.today()

    if task.frequency == FrequencyType.DIARIA:
        period_start = today
    elif task.frequency == FrequencyType.SEMANAL:
        period_start = today - timedelta(days=7)
    else:  # CADA_N_DIAS
        n = task.interval_days or 1
        period_start = today - timedelta(days=n)

    log = (
        db.query(TaskLog)
        .filter(
            TaskLog.task_id == task.id,
            TaskLog.completed_date >= period_start,
        )
        .first()
    )
    return log is not None


def count_tasks_completed_today(db: Session, user_id: int) -> int:
    """Cuenta cuántas tareas del usuario se completaron HOY (para el modo eufórico)."""
    today = date.today()
    return (
        db.query(TaskLog)
        .join(Task)
        .filter(Task.user_id == user_id, TaskLog.completed_date == today)
        .count()
    )


def apply_completion_reward(db: Session, pet: Pet, points: int) -> None:
    """Sube la felicidad de la mascota al completar una tarea, con tope en 100."""
    pet.happiness_level = min(100, pet.happiness_level + points * 10)
    pet.last_interaction_at = datetime.utcnow()


def apply_decay_if_inactive(db: Session, pet: Pet, hours_threshold: int = 5, decay: int = 5) -> bool:
    """
    Si han pasado más de `hours_threshold` horas sin interacción,
    baja la felicidad. Devuelve True si hubo decay (útil para
    decidir si disparar una notificación tipo "hey no me olvides").
    """
    elapsed = datetime.utcnow() - pet.last_interaction_at
    if elapsed >= timedelta(hours=hours_threshold):
        pet.happiness_level = max(0, pet.happiness_level - decay)
        pet.last_interaction_at = datetime.utcnow()
        return True
    return False