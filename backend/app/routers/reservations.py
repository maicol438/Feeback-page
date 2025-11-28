from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlalchemy.orm import Session
from app import crud, schemas
from app.db.session import get_db

router = APIRouter()

@router.get("/", response_model=List[schemas.ReservationOut])
def list_reservations(skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    return crud.get_reservations(db, skip=skip, limit=limit)


@router.post("/", response_model=schemas.ReservationOut)
def create_reservation(reservation: schemas.ReservationCreate, db: Session = Depends(get_db)):
    apt = crud.get_apartment(db, reservation.apartment_id)
    if not apt:
        raise HTTPException(status_code=404, detail="Apartment not found")
    return crud.create_reservation(db, reservation)
