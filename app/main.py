from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.presentation.api import router as api_router
from app.infrastructure.database import Base, engine
import logging

# Configure basic centralized logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)
logger = logging.getLogger(__name__)

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Cloud-Ready Intelligent Microservice",
    description="An AI-powered note-taking microservice built with Clean Architecture.",
    version="1.0.0"
)

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API Router
app.include_router(api_router, prefix="/api/v1")

@app.on_event("startup")
async def startup_event():
    logger.info("Starting up the microservice...")

@app.on_event("shutdown")
async def shutdown_event():
    logger.info("Shutting down the microservice...")

@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok", "message": "Service is healthy"}
