from fastapi import APIRouter, Depends, HTTPException

from sqlalchemy.orm import Session

from database import get_db

from dependencies import get_current_user

from dependencies import admin_only

import crud

import schemas

router = APIRouter(prefix="/parking-lots",tags=["Parking Lots"])

# POST PARKING --------------------------------------------------------

@router.post("/")

def create_parking(

    parking: schemas.ParkingLotCreate,

    db: Session = Depends(get_db)

):

    return crud.create_parking(db, parking)

# GET ALL PARKING ---------------------------------------------------------

@router.get("/")

def get_all(

    db: Session = Depends(get_db)

):

    return crud.get_all_parking(db)


# GET PARKING BY ID -----------------------------------------------------

@router.get("/{parking_id}")

def get_one(

    parking_id: int,

    db: Session = Depends(get_db)

):

    parking = crud.get_parking(db, parking_id)

    if not parking:

        raise HTTPException(

            status_code=404,

            detail="Parking Lot Not Found"

        )

    return parking

# PUT PARKING BY ID ----------------------------------------------------

@router.put("/{parking_id}")

def update(

    parking_id: int,

    parking: schemas.ParkingLotUpdate,

    db: Session = Depends(get_db)

):

    result = crud.update_parking(

        db,

        parking_id,

        parking
    )

    if not result:

        raise HTTPException(

            status_code=404,

            detail="Parking Lot Not Found"

        )

    return result

# DELETE PARKING BY ID -----------------------------------------------

@router.delete("/{parking_id}")

def delete(

    parking_id: int,

    db: Session = Depends(get_db)

):

    result = crud.delete_parking(

        db,

        parking_id
    )

    if not result:

        raise HTTPException(

            status_code=404,

            detail="Parking Lot Not Found"

        )

    return {

        "message": "Parking Deleted Successfully"

    }