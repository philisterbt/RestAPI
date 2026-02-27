from sqlalchemy.orm import Session
from app.domain import models, schemas
from app.infrastructure.ai_service import generate_note_summary

def get_notes(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    return db.query(models.Note).filter(models.Note.owner_id == user_id).offset(skip).limit(limit).all()

def create_user_note(db: Session, note: schemas.NoteCreate, user_id: int):
    # Call AI Service for summary
    summary = generate_note_summary(note.content)
    
    db_note = models.Note(
        title=note.title,
        content=note.content,
        owner_id=user_id, 
        ai_summary=summary
    )
    db.add(db_note)
    db.commit()
    db.refresh(db_note)
    return db_note
