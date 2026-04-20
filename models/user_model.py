from sqlalchemy import Column, Integer, String , Boolean
from database_config.db import Base

class Usermodel(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    username = Column(String, nullable=False)
    hashed_password = Column(String, nullable=False)