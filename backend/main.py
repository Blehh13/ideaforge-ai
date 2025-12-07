from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os
from dotenv import load_dotenv
import logging

from routes import ideas, ratings, critiques, chatbot

load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="IdeaForge API",
    description="AI-powered idea generation, rating, and critique platform",
    version="2.0.0",
    docs_url="/api/docs",
    redoc_url="/api/redoc"
)

# CORS middleware - allow all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(ideas.router)
app.include_router(ratings.router)
app.include_router(critiques.router)
app.include_router(chatbot.router)

# Startup event
@app.on_event("startup")
async def startup_event():
    """Initialize on startup."""
    logger.info("✅ IdeaForge API is running")
    logger.info("📚 API Docs: /api/docs")

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {
        "status": "healthy",
        "service": "IdeaForge API",
        "version": "2.0.0",
        "features": ["ideas", "ratings", "critiques", "chatbot"]
    }

# Root endpoint
@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "message": "Welcome to IdeaForge API",
        "version": "2.0.0",
        "docs": "/api/docs",
        "health": "/health",
        "endpoints": {
            "ideas": "/api/ideas/generate",
            "ratings": "/api/ratings/",
            "critiques": "/api/critiques/",
            "chatbot": "/api/chat"
        }
    }

# Global exception handler
@app.exception_handler(Exception)
async def global_exception_handler(request, exc: Exception):
    """Handle uncaught exceptions."""
    logger.error(f"Error: {exc}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=port,
        reload=True
    )
