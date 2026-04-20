from datetime import datetime, timezone
from schemas.notes_schema import Noteschema, NoteUpdateSchema
from sqlalchemy.orm import Session
from models.notes_model import Notesmodel
from fastapi import HTTPException
from models.user_model import Usermodel



def create_note(body: Noteschema, db: Session, user: Usermodel):
    
    data = body.model_dump()

    new_note = Notesmodel(description=data["content"], is_completed=data["is_completed"], user_id=user.id)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)


    return new_note


def get_all_notes(db: Session, user: Usermodel, skip: int = 0, limit: int = 5):
    notes = db.query(Notesmodel).filter(Notesmodel.user_id == user.id, Notesmodel.deleted_at == None).offset(skip).limit(limit).all()
    return notes


def get_one_note(note_id: int, db: Session, user: Usermodel):
    note = db.query(Notesmodel).filter(Notesmodel.id == note_id, Notesmodel.user_id == user.id, Notesmodel.deleted_at == None).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    return note



def update_note(note_id: int, body: NoteUpdateSchema, db: Session, user: Usermodel):
    note = db.query(Notesmodel).get(note_id)

    if not note:
        raise HTTPException(status_code=404, detail="ID is not valid")
    
    if note.user_id != user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this note")

    update_data = body.model_dump(exclude_unset=True)

    if "content" in update_data:
        update_data["description"] = update_data.pop("content")

    for field, value in update_data.items():
        setattr(note, field, value)

    db.commit()
    db.refresh(note)

    return note



def delete_note(note_id: int, db: Session, user: Usermodel):
    note = db.query(Notesmodel).filter(Notesmodel.id == note_id, Notesmodel.user_id == user.id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    
    note.deleted_at = datetime.now(timezone.utc)

    db.commit()

    return None