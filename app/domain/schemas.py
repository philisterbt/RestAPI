from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class NoteBase(BaseModel):
    title: str
    content: str
    
class NoteCreate(NoteBase):
    pass

class NoteResponse(NoteBase):
    id: int
    ai_summary: Optional[str] = None
    created_at: datetime
    owner_id: int

    class Config:
        from_attributes = True

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserResponse(UserBase):
    id: int
    is_active: bool
    notes: List[NoteResponse] = []

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
