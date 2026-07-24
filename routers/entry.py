from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import crud
import schemas

from database import get_db

router = APIRouter(prefix="/entries",tags=["Vehicle Entries"])

# POST ENTRY -------------------------------------------------

@router.post("/")

def create(

    entry: schemas.VehicleEntryCreate,

    db: Session = Depends(get_db)

):

    return crud.create_entry(db, entry)

# GET ENTRY --------------------------------------------

@router.get("/")

def get_all(

    db: Session = Depends(get_db)

):

    return crud.get_all_entries(db)

# GET ENTRY BY ID -----------------------------------------

@router.get("/{entry_id}")

def get_one(

    entry_id: int,

    db: Session = Depends(get_db)

):

    entry = crud.get_entry(db, entry_id)

    if not entry:

        raise HTTPException(

            status_code=404,

            detail="Entry Not Found"

        )

    return entry

# PUT ENTRY BY ID ------------------------------------------

@router.put("/{entry_id}")

def exit_vehicle(

    entry_id: int,

    data: schemas.VehicleEntryUpdate,

    db: Session = Depends(get_db)

):

    result = crud.update_exit(

        db,

        entry_id,

        data

    )

    if not result:

        raise HTTPException(

            status_code=404,

            detail="Entry Not Found"

        )

    return result