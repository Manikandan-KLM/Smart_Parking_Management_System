from fastapi import Depends, HTTPException
from jose import jwt, JWTError
from fastapi.security import OAuth2PasswordBearer

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)

SECRET_KEY = "parkingsecret"
ALGORITHM = "HS256"

def get_current_user(
    token: str = Depends(oauth2_scheme)
):

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except JWTError:

        raise HTTPException(
            status_code=401,
            detail="Invalid Token"
        )


# Admin can manage all modules ---------------------------------------------


def admin_only(current_user):

    if current_user["role"] != "Admin":

        raise HTTPException(

            status_code=403,

            detail="Only Admin Allowed"
        )

    return current_user

# Parking Managers can manage parking operations ------------------------------

def manager_or_admin(current_user=Depends(get_current_user)):

    if current_user["role"] not in [

        "Admin",

        "Parking Manager"

    ]:

        raise HTTPException(

            status_code=403,

            detail="Access Denied"

        )

    return current_user