# Smart Parking Management System (FastAPI)

## Project Overview

The Smart Parking Management System is a backend REST API developed using FastAPI. It allows administrators and parking managers to manage parking lots, vehicle entries/exits, payments, and reports. Customers can view only their own parking history.

## Features

- JWT Authentication
- Role-Based Authorization
- Parking Lot Management
- Vehicle Entry & Exit Management
- Automatic Parking Slot Allocation
- Parking Fee Calculation
- Payment Management
- Reports & Search
- Pagination
- SQLite Database

## Tech Stack

- Python 3.9+
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- JWT Authentication
- Uvicorn

---

## Project Structure

```
Smart_Parking_Management_System/
│
├── main.py
├── database.py
├── models.py
├── schemas.py
├── crud.py
├── security.py
├── dependencies.py
├── requirements.txt
├── parking.db
│
├── routers/
│   ├── auth.py
│   ├── parking.py
│   ├── entry.py
│   ├── payment.py
│   └── report.py
│
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone <https://github.com/Manikandan-KLM/Smart_Parking_Management_System>
cd parking_system
```

### 2. Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is not available:

```bash
pip install fastapi uvicorn sqlalchemy python-jose passlib bcrypt python-multipart pydantic[email]
```

---

## Run the Application

```bash
uvicorn main:app --reload
```

Server:

```
http://127.0.0.1:8000
```

Swagger UI:

```
http://127.0.0.1:8000/docs
```

ReDoc:

```
http://127.0.0.1:8000/redoc
```

---

## Authentication

### Register

```
POST /auth/register
```

### Login

```
POST /auth/login
```

After login, copy the JWT access token.

Click **Authorize** in Swagger UI.

Enter:

```
Bearer <your_access_token>
```

---

## Roles

### Admin

- Manage Users
- Manage Parking Lots
- Manage Vehicle Entries
- Manage Payments
- View Reports

### Parking Manager

- Manage Parking Lots
- Manage Vehicle Entry & Exit
- Manage Payments

### Customer

- View Own Parking History
- View Own Payments

---

## Main APIs

### Authentication

- POST /auth/register
- POST /auth/login

### Parking Lots

- POST /parking-lots
- GET /parking-lots
- GET /parking-lots/{id}
- PUT /parking-lots/{id}
- DELETE /parking-lots/{id}

### Vehicle Entry

- POST /entries
- GET /entries
- GET /entries/{id}
- PUT /entries/{id}

### Payments

- POST /payments
- GET /payments
- GET /payments/{id}

### Reports

- Search vehicle by registration number
- Filter by parking date
- Filter by payment status
- Daily revenue report
- Pagination support

---

## Business Rules

- Vehicle number must be unique while parked.
- Parking slot is allocated automatically.
- Parking fee is calculated using entry and exit time.
- Parking slot is released automatically after vehicle exit.
- Duplicate payments are not allowed.
- Vehicle number is mandatory.
- Entry time must be before exit time.
- JWT Authentication is required.
- Customers can view only their own parking history.

---

## Database

Default database:

```
SQLite
```

Database file:

```
parking.db
```

---

## Testing

Use Swagger UI:

```
http://127.0.0.1:8000/docs
```

Test APIs in the following order:

1. Register
2. Login
3. Authorize using JWT
4. Create Parking Lot
5. Create Vehicle Entry
6. Update Vehicle Exit
7. Create Payment
8. View Reports

---

## Author
Manikandan 
(Python Developer)