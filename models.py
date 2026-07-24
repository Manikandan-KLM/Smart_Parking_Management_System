from sqlalchemy import Column,Integer,String, Float, DateTime,  ForeignKey
from database import Base
from datetime import datetime


class User(Base):

    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)

    username=Column(String,unique=True,index=True)

    email=Column(String,unique=True)

    password=Column(String)

    role=Column(String)

# PARKING MODEL -------------------------------------------------------------------

class ParkingLot(Base):

    __tablename__ = "parking_lots"

    id = Column(Integer, primary_key=True, index=True)

    parking_name = Column(String, nullable=False)

    location = Column(String, nullable=False)

    total_slots = Column(Integer, nullable=False)

    available_slots = Column(Integer, nullable=False)

    status = Column(String, default="Open")

    occupied_slots = Column(Integer, default=0)

# VEHICLE MODEL ------------------------------------------------------------------

class VehicleEntry(Base):

    __tablename__ = "vehicle_entries"

    id = Column(Integer, primary_key=True, index=True)

    customer_id = Column(Integer)

    vehicle_number = Column(String, unique=True)

    vehicle_type = Column(String)

    entry_time = Column(DateTime, default=datetime.utcnow)

    exit_time = Column(DateTime, nullable=True)

    slot_number = Column(String)

    parking_fee = Column(Float, default=0)

# PAYMENT MODEL -------------------------------------------------------------------

class Payment(Base):

    __tablename__ = "payments"

    id = Column(Integer, primary_key=True, index=True)

    entry_id = Column(Integer, ForeignKey("vehicle_entries.id"), unique=True)

    amount = Column(Float, nullable=False)

    payment_method = Column(String)

    payment_status = Column(String, default="Pending")