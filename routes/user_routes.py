from fastapi import APIRouter, status , Depends
from sqlalchemy.orm import Session
from database_config.db import get_db
from schemas.user_schema import Loginschema, Userschema, Userresponseschema
from controllers import user_controller

user_routes = APIRouter(prefix="/user")

@user_routes.post("/signup", response_model=Userresponseschema, status_code=status.HTTP_201_CREATED)
def register(body: Userschema, db: Session = Depends(get_db)):
    return user_controller.register(body, db)


@user_routes.post("/login", status_code=status.HTTP_200_OK)
def login(body: Loginschema, db: Session = Depends(get_db)):
    return user_controller.login(body, db)






