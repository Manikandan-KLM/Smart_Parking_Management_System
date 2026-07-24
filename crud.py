from fastapi import HTTPException
from models import User
from security import hash_password

from models import ParkingLot, VehicleEntry, Payment

from sqlalchemy import func


def get_user(db,username):

    return db.query(User).filter(
        User.username==username
    ).first()


def create_user(db,user):

    db_user=User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password),
        role=user.role
    )

    db.add(db_user)

    db.commit()

    db.refresh(db_user)

    return db_user

# CREATE PARKING -------------------------------------------------------------

def create_parking(db, parking):

    db_parking = ParkingLot(

        parking_name=parking.parking_name,

        location=parking.location,

        total_slots=parking.total_slots,

        available_slots=parking.available_slots,

        status=parking.status
    )

    db.add(db_parking)

    db.commit()

    db.refresh(db_parking)

    return db_parking

# GET ALL PARKING  ----------------------------------------------------------------

def get_all_parking(db):

    return db.query(ParkingLot).all()

# GET ONE PARKING ----------------------------------------------------------------

def get_parking(db, parking_id):

    return db.query(ParkingLot).filter(

        ParkingLot.id == parking_id

    ).first()

# UPDATE PARKING ----------------------------------------------------------------

def update_parking(db, parking_id, parking):

    db_parking = get_parking(db, parking_id)

    if not db_parking:

        return None

    db_parking.parking_name = parking.parking_name

    db_parking.location = parking.location

    db_parking.total_slots = parking.total_slots

    db_parking.available_slots = parking.available_slots

    db_parking.status = parking.status

    db.commit()

    db.refresh(db_parking)

    return db_parking

# DELETE PARKING -------------------------------------------------------

def delete_parking(db, parking_id):

    parking = get_parking(db, parking_id)

    if not parking:

        return None

    db.delete(parking)

    db.commit()

    return parking

# VEHICLE --------------------------------------------------------------------------------------

# CREATE ENTRY ---------------------------------

def create_entry(db, entry):

    # Vehicle already parked check----------------------

    existing = db.query(VehicleEntry).filter(
        VehicleEntry.vehicle_number == entry.vehicle_number,
        VehicleEntry.exit_time == None
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Vehicle already parked"
        )

    # Find parking lot with available slots-----------------------

    parking = db.query(ParkingLot).filter(
        ParkingLot.available_slots > 0
    ).first()

    if not parking:
        raise HTTPException(
            status_code=400,
            detail="Parking Full"
        )

    # Allocate next slot---------------------

    slot_number = f"SLOT-{parking.occupied_slots + 1}"

    db_entry = VehicleEntry(
        customer_id=entry.customer_id,
        vehicle_number=entry.vehicle_number,
        vehicle_type=entry.vehicle_type,
        slot_number=slot_number
    )

    parking.available_slots -= 1
    parking.occupied_slots += 1

    if parking.available_slots == 0:
        parking.status = "Full"

    db.add(db_entry)

    db.commit()

    db.refresh(db_entry)

    return db_entry

# GET ALL ENTRY ---------------------

def get_all_entries(db):

    return db.query(VehicleEntry).all()

# GET ENTRY BY ID -----------------

def get_entry(db, entry_id):

    return db.query(VehicleEntry).filter(

        VehicleEntry.id == entry_id

    ).first()

# UPDATE EXIT ------------------------------------

from datetime import datetime

def update_exit(db, entry_id, data):

    entry = get_entry(db, entry_id)

    if data.exit_time <= entry.entry_time:

        raise HTTPException(

        status_code=400,

        detail="Exit time must be greater than entry time"

        )


    if not entry:

        return None

    entry.exit_time = data.exit_time

    hours = (

        entry.exit_time - entry.entry_time

    ).total_seconds() / 3600

    if hours <= 1:

        fee = 50

    else:

        fee = hours * 50

    entry.parking_fee = fee

    parking = db.query(ParkingLot).first()

    parking.available_slots += 1

    parking.occupied_slots -= 1

    parking.status = "Open"

    db.commit()

    db.refresh(entry)

    return entry

# PAYMENT ------------------------------------------------------------------------------------------

# CREATE PAYMENT -----------------------

def create_payment(db, payment):

    # Duplicate Payment Check-------------------------

    existing = db.query(Payment).filter(
        Payment.entry_id == payment.entry_id
    ).first()

    if existing:
        raise HTTPException(
        status_code=400,
        detail="Payment already exists"
    )

    if existing:
        return None

    entry = db.query(VehicleEntry).filter(
        VehicleEntry.id == payment.entry_id
    ).first()

    if not entry:
        return "ENTRY_NOT_FOUND"

    db_payment = Payment(
        entry_id=payment.entry_id,
        amount=entry.parking_fee,
        payment_method=payment.payment_method,
        payment_status="Paid"
    )

    db.add(db_payment)

    db.commit()

    db.refresh(db_payment)

    return db_payment

# GET ALL PAYMENTS ---------------------------------------

def get_all_payments(db):

    return db.query(Payment).all()

# GET ALL PAYMENTS --------------------------------------

def get_payment(db, payment_id):

    return db.query(Payment).filter(
        Payment.id == payment_id
    ).first()


# SEARCH VECHICLE --------------------------------

def search_vehicle(db, vehicle_number):

    return db.query(VehicleEntry).filter(
        VehicleEntry.vehicle_number.contains(vehicle_number)
    ).all()

# FILTER PARKING RECORDS BY DATE----------------------

def filter_by_date(db, date):

    return db.query(VehicleEntry).filter(
        func.date(VehicleEntry.entry_time) == date
    ).all()

# FILTER BY PAYMENT STATUS ------------------------------

def filter_payment_status(db, status):

    return db.query(Payment).filter(
        Payment.payment_status == status
    ).all()

# DAILY PARKING REVENUE----------------------------------

def daily_revenue(db, date):

    revenue = db.query(
        func.sum(Payment.amount)
    ).join(
        VehicleEntry,
        Payment.entry_id == VehicleEntry.id
    ).filter(
        func.date(VehicleEntry.entry_time) == date,
        Payment.payment_status == "Paid"
    ).scalar()

    return {
        "date": date,
        "total_revenue": revenue or 0
    }

# PAGINATION --------------------------------

def get_entries(db, page=1, limit=10):

    offset = (page - 1) * limit

    return db.query(VehicleEntry).offset(offset).limit(limit).all()