from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas
from app.db import get_db

router = APIRouter()

@router.get("/")
def get_apartments(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_apartments(db, skip=skip, limit=limit)


@router.post("/", response_model=schemas.ApartmentOut)
def create_apartment(apartment: schemas.ApartmentCreate, db: Session = Depends(get_db)):
    return crud.create_apartment(db, apartment)


@router.get("/{apartment_id}", response_model=schemas.ApartmentOut)
def get_apartment(apartment_id: int, db: Session = Depends(get_db)):
    db_apt = crud.get_apartment(db, apartment_id)
    if not db_apt:
        raise HTTPException(status_code=404, detail="Apartment not found")
    return db_apt


@router.put("/{apartment_id}", response_model=schemas.ApartmentOut)
def update_apartment(apartment_id: int, apt_in: schemas.ApartmentUpdate, db: Session = Depends(get_db)):
    updated = crud.update_apartment(db, apartment_id, apt_in)
    if not updated:
        raise HTTPException(status_code=404, detail="Apartment not found")
    return updated


@router.delete("/{apartment_id}")
def delete_apartment(apartment_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_apartment(db, apartment_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Apartment not found")
    return {"detail": "Deleted"}
