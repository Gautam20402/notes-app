from fastapi import APIRouter, Depends, status
from controllers import notes_controller 
from schemas.notes_schema import Noteschema, NoteUpdateSchema , Noteresponseschema
from database_config.db import get_db
from sqlalchemy.orm import Session
from services.auth import authenticate
from models.user_model import Usermodel
from typing import List


notes_routes = APIRouter(prefix="/notes")

@notes_routes.post("/create", status_code=status.HTTP_201_CREATED , response_model=Noteresponseschema)
def create_note(body: Noteschema, db: Session = Depends(get_db), user: Usermodel = Depends(authenticate)):
    return notes_controller.create_note(body, db, user)


@notes_routes.get("/allnotes", status_code=status.HTTP_200_OK , response_model=list[Noteresponseschema])
def get_all_notes(db: Session = Depends(get_db), user: Usermodel = Depends(authenticate), skip: int = 0, limit: int = 5):
    return notes_controller.get_all_notes(db, user, skip, limit)

@notes_routes.get("/{note_id}", status_code=status.HTTP_200_OK, response_model=Noteresponseschema)
def get_one_note(note_id: int, db: Session = Depends(get_db), user: Usermodel = Depends(authenticate)):
    return notes_controller.get_one_note(note_id, db, user)

@notes_routes.put("/update/{note_id}", status_code=status.HTTP_201_CREATED)
def update_note(note_id: int, body: NoteUpdateSchema, db: Session = Depends(get_db), user: Usermodel = Depends(authenticate)):
    return notes_controller.update_note(note_id, body, db, user)

@notes_routes.delete("/delete/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int, db: Session = Depends(get_db), user: Usermodel = Depends(authenticate)):
    return notes_controller.delete_note(note_id, db, user)

