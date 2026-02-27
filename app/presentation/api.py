from fastapi import APIRouter
from app.presentation import auth_routes, note_routes

router = APIRouter()

router.include_router(auth_routes.router, prefix="/auth", tags=["Authentication"])
router.include_router(note_routes.router, prefix="/notes", tags=["Notes"])
