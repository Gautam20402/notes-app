from schemas.user_schema import Loginschema, Userschema
from sqlalchemy.orm import Session
from models.user_model import Usermodel
from fastapi import HTTPException, status
from passlib.context import CryptContext
from jose import jwt
from services.settings import settings
from datetime import datetime, timedelta



pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str):
    return pwd_context.hash(password)



def  register(body: Userschema, db: Session):
    
    is_user = db.query(Usermodel).filter(Usermodel.username == body.username).first()
    if is_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username already exists")
    
    
    hashed_password = hash_password(body.password)

    new_user = Usermodel(
        name=body.name, 
        username=body.username, 
        hashed_password=hashed_password
        )
    

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user



def login(body: Loginschema, db: Session):
    user = db.query(Usermodel).filter(Usermodel.username == body.username).first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    if not pwd_context.verify(body.password, user.hashed_password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid password")
    

    expire = datetime.utcnow() + timedelta(minutes=settings.expiretime)

    token = jwt.encode(
        {
            "sub": str(user.id),  
            "exp": expire
        },
        settings.secretkey,
        algorithm=settings.algorithm
    )
    
    return {"token": token}



