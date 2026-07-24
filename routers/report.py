from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
import crud

router = APIRouter(prefix="/reports",tags=["Reports"])

@router.get("/search")

def search_vehicle(
    vehicle_number: str,
    db: Session = Depends(get_db)
):

    return crud.search_vehicle(db, vehicle_number)

# FILTER PARKING RECORDS BY DATE----------------------

@router.get("/date")

def filter_date(
    date: str,
    db: Session = Depends(get_db)
):

    return crud.filter_by_date(db, date)

# FILTER BY PAYMENT STATUS ------------------------------

@router.get("/payment-status")

def payment_status(
    status: str,
    db: Session = Depends(get_db)
):

    return crud.filter_payment_status(db, status)

# DAILY PARKING REVENUE----------------------------------

@router.get("/daily-revenue")

def revenue(
    date: str,
    db: Session = Depends(get_db)
):

    return crud.daily_revenue(db, date)

# PAGINATION -------------------------------------------

@router.get("/entries")

def entries(
    page: int = 1,
    limit: int = 10,
    db: Session = Depends(get_db)
):

    return crud.get_entries(
        db,
        page,
        limit
    )