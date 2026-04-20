from datetime import datetime

from sqlalchemy import Column, Integer, String,Boolean , ForeignKey , DateTime
from database_config.db import Base

class Notesmodel(Base):
    __tablename__ = "notes"

    id = Column(Integer, primary_key=True)
    description = Column(String)
    is_completed = Column(Boolean, default=False)

    deleted_at = Column(DateTime, nullable=True)

    user_id = Column(Integer, ForeignKey("users.id"))



