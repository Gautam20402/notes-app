from fastapi import Request, HTTPException, status, Depends
from sqlalchemy.orm import Session
from database_config.db import get_db
from jose import jwt, JWTError  
from services.settings import settings
from models.user_model import Usermodel


def authenticate(request: Request, db: Session = Depends(get_db)):
    try:
        auth_header = request.headers.get("Authorization")

        if not auth_header:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token is missing"
            )

        parts = auth_header.split(" ")

        if len(parts) != 2 or parts[0] != "Bearer":
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token format"
            )

        token = parts[1]


        payload = jwt.decode(
            token,
            settings.secretkey,
            algorithms=[settings.algorithm]
        )

        user_id = payload.get("sub")

        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token payload"
            )

        user = db.query(Usermodel).filter(Usermodel.id == int(user_id)).first()

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User not found"
            )

        return user

    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token"
        )