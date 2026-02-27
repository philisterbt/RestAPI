from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List

from app.domain import schemas, models
from app.infrastructure.database import get_db
from app.application import note_service
from app.presentation.auth_routes import get_current_user
import logging

logger = logging.getLogger(__name__)

router = APIRouter()

@router.post("/", response_model=schemas.NoteResponse)
def create_note(
    note: schemas.NoteCreate, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    logger.info(f"User {current_user.id} is creating a new note.")
    return note_service.create_user_note(db=db, note=note, user_id=current_user.id)

@router.get("/", response_model=List[schemas.NoteResponse])
def read_notes(
    skip: int = 0, 
    limit: int = 100, 
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    logger.info(f"User {current_user.id} requested their notes.")
    notes = note_service.get_notes(db, user_id=current_user.id, skip=skip, limit=limit)
    return notes
