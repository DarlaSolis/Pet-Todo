"""
Al arrancar la app, nos aseguramos de que exista el usuario por
defecto (id=1) y su mascota. Así no hay que registrarse para nada,
como pedimos: un solo usuario fijo por ahora.
"""

from sqlalchemy.orm import Session
from app.models.models import User, Pet


def ensure_default_user_and_pet(db: Session) -> None:
    user = db.query(User).filter(User.id == 1).first()
    if not user:
        user = User(id=1, name="Usuario")
        db.add(user)
        db.commit()
        db.refresh(user)

    pet = db.query(Pet).filter(Pet.user_id == user.id).first()
    if not pet:
        pet = Pet(user_id=user.id, name="Nina", happiness_level=50)
        db.add(pet)
        db.commit()