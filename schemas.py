from pydantic import BaseModel,EmailStr
from datetime import datetime


class UserCreate(BaseModel):

    username:str

    email:EmailStr

    password:str

    role:str


class UserLogin(BaseModel):

    username:str

    password:str


class TokenResponse(BaseModel):

    access_token:str

    token_type:str

# PARKING SCHEMAS -----------------------------------------------------------------------

class ParkingLotCreate(BaseModel):

    parking_name: str

    location: str

    total_slots: int

    available_slots: int

    status: str


class ParkingLotUpdate(BaseModel):

    parking_name: str

    location: str

    total_slots: int

    available_slots: int

    status: str


class ParkingLotResponse(BaseModel):

    id: int

    parking_name: str

    location: str

    total_slots: int

    available_slots: int

    status: str

    class Config:

        from_attributes = True

# VEHICLE SCHEMAS --------------------------------------------------------

class VehicleEntryCreate(BaseModel):

    customer_id: int

    vehicle_number: str

    vehicle_type: str


class VehicleEntryUpdate(BaseModel):

    exit_time: datetime


class VehicleEntryResponse(BaseModel):

    id: int

    customer_id: int

    vehicle_number: str

    vehicle_type: str

    entry_time: datetime

    exit_time: datetime | None

    slot_number: str

    parking_fee: float

    class Config:

        from_attributes = True

# PAYMENT SCHEMAS ------------------------------------------------------------------------

class PaymentCreate(BaseModel):

    entry_id: int

    payment_method: str


class PaymentResponse(BaseModel):

    id: int

    entry_id: int

    amount: float

    payment_method: str

    payment_status: str

    class Config:
        from_attributes = True