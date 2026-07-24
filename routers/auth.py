from fastapi import APIRouter,Depends,HTTPException

from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy.orm import Session

from database import get_db

from models import User

from schemas import TokenResponse

import schemas

import crud

from security import verify_password,create_access_token

router=APIRouter(prefix="/auth",tags=["Authentication"])

# REGISTER  API -----------------------------------------------------

@router.post("/register")

def register(user:schemas.UserCreate,
             db:Session=Depends(get_db)):

    existing=crud.get_user(db,user.username)

    if existing:

        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    return crud.create_user(db,user)

# LOGIN API -----------------------------------------------------------------

@router.post("/login")

@router.post('/login', response_model=TokenResponse)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(), 
    db: Session = Depends(get_db)):

    db_user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    # Check email
    if not db_user:
        raise HTTPException(
            status_code=401,
            detail='Invalid email or password'
        )

    # Check password
    if not verify_password(form_data.password, db_user.password):
        raise HTTPException(
            status_code=401,
            detail='Invalid email or password'
        )

    # Create JWT
    token = create_access_token(
        data={
            'sub': str(db_user.id),
            'role': db_user.role
        }
    )

    return {
        'access_token': token,
        'token_type': 'bearer'
    }