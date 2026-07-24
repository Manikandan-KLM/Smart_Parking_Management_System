from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas

from database import get_db

router = APIRouter(prefix="/payments",tags=["Payments"])

# POST PAYMENTS ---------------------------------------------

@router.post("/")

def create_payment(
    payment: schemas.PaymentCreate,
    db: Session = Depends(get_db)
):

    result = crud.create_payment(db, payment)

    if result is None:
        raise HTTPException(
            status_code=400,
            detail="Payment already completed"
        )

    if result == "ENTRY_NOT_FOUND":
        raise HTTPException(
            status_code=404,
            detail="Parking Entry Not Found"
        )

    return result

# GET PAYMENTS --------------------------------------

@router.get("/")

def get_all(
    db: Session = Depends(get_db)
):

    return crud.get_all_payments(db)

# GET PAYMENTS BY ID -------------------------------

@router.get("/{payment_id}")

def get_one(
    payment_id: int,
    db: Session = Depends(get_db)
):

    payment = crud.get_payment(db, payment_id)

    if not payment:
        raise HTTPException(
            status_code=404,
            detail="Payment Not Found"
        )

    return payment