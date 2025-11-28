from sqlalchemy.orm import Session
from app import models, schemas

# =========================
#   APARTMENTS CRUD
# =========================

def get_apartments(db: Session, skip: int = 0, limit: int = 50):
    return db.query(models.Apartment).offset(skip).limit(limit).all()


def get_apartment(db: Session, apartment_id: int):
    return db.query(models.Apartment).filter(models.Apartment.id == apartment_id).first()


def create_apartment(db: Session, apartment: schemas.ApartmentCreate):
    db_apt = models.Apartment(
        name=apartment.name,
        description=apartment.description,
        price=apartment.price,
        location=apartment.location
    )
    db.add(db_apt)
    db.commit()
    db.refresh(db_apt)
    return db_apt


def update_apartment(db: Session, apartment_id: int, apartment: schemas.ApartmentUpdate):
    db_apt = db.query(models.Apartment).filter(models.Apartment.id == apartment_id).first()
    if not db_apt:
        return None

    for field, value in apartment.dict(exclude_unset=True).items():
        setattr(db_apt, field, value)

    db.commit()
    db.refresh(db_apt)
    return db_apt


def delete_apartment(db: Session, apartment_id: int):
    db_apt = db.query(models.Apartment).filter(models.Apartment.id == apartment_id).first()
    if not db_apt:
        return None

    db.delete(db_apt)
    db.commit()
    return True
