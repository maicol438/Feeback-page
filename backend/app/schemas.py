from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List


# ======================
#  APARTMENT SCHEMAS
# ======================

class ApartmentBase(BaseModel):
    title: str
    description: Optional[str] = None
    city: Optional[str] = None
    price: int
    available: Optional[bool] = True


class ApartmentCreate(ApartmentBase):
    pass


class ApartmentUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    city: Optional[str] = None
    price: Optional[int] = None
    available: Optional[bool] = None


class ReservationOut(BaseModel):
    id: int
    student_name: str
    start_date: datetime
    end_date: Optional[datetime]

    class Config:
        orm_mode = True


class ApartmentOut(ApartmentBase):
    id: int
    reservations: List[ReservationOut] = []

    class Config:
        orm_mode = True


# ======================
#  RESERVATION SCHEMAS
# ======================

class ReservationBase(BaseModel):
    student_name: str
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


class ReservationCreate(ReservationBase):
    apartment_id: int


class ReservationUpdate(BaseModel):
    student_name: Optional[str] = None
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None


class ReservationDetail(ReservationBase):
    id: int
    apartment_id: int

    class Config:
        orm_mode = True
