from typing import Optional
from pydantic import BaseModel

class Noteschema(BaseModel):
    content: str
    is_completed: bool = False  


class NoteUpdateSchema(BaseModel):
    content: Optional[str] = None
    is_completed: Optional[bool] = None


class Noteresponseschema(BaseModel):
    id: int
    description: str
    is_completed: bool
    user_id: Optional[int] = None