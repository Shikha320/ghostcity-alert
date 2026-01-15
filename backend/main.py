"""
Main FastAPI application entry point.
GhostCity Alert - Urban Safety Intelligence Platform.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from contextlib import asynccontextmanager
from app.database import init_db
from app.config import settings
from app.routers import incidents
from app.routers import auth
from app.routers import notifications


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Application lifespan events.
    Handles startup and shutdown tasks.
    """
    # Startup: Initialize database
    print("🚀 Starting GhostCity Alert - Urban Safety Intelligence API...")
    print(f"📊 Initializing database...")
    init_db()
    print("✅ Database initialized successfully")
    
    yield
    
    # Shutdown
    print("🛑 Shutting down GhostCity Alert API...")


# Create FastAPI application
app = FastAPI(
    title=settings.APP_NAME,
    description="""
    # GhostCity Alert API - Urban Safety Intelligence
    
    A comprehensive backend API for real-time urban safety using:
    - 🛡️ Anonymous crowd-sourced safety reports
    - 📍 Geospatial incident heatmaps
    - 🤖 AI-powered safety risk analysis
    - 🗺️ Safe route recommendations
    
    ## Features
    - Report unsafe zones anonymously
    - Access real-time safety heatmaps
    - Calculate safety scores for any location
    - Get safe route recommendations
    - Receive safety alerts for monitored areas
    
    ## Quick Start
    1. Configure `.env` file with API keys
    2. Set up PostgreSQL database
    3. Run migrations: `alembic upgrade head`
    4. Start server: `uvicorn main:app --reload`
    
    ## Frontend Integration
    All endpoints return JSON responses ready for React/Vue/Angular frontends.
    CORS is enabled for specified origins.
    """,
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    lifespan=lifespan
)

# Configure CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# Include routers
app.include_router(incidents.router, prefix="/api/v1")
app.include_router(auth.router, prefix="/api/v1")
app.include_router(notifications.router, prefix="/api/v1")


@app.get("/")
async def root():
    """
    Root endpoint - API health check and information.
    """
    return {
        "message": "GhostCity Alert - Urban Safety Intelligence API",
        "version": "1.0.0",
        "status": "operational",
        "docs": "/docs",
        "endpoints": {
            "incidents": "/api/v1/incidents",
            "safety_score": "/api/v1/incidents/safety-score",
            "heatmap": "/api/v1/incidents/heatmap",
            "auth": "/api/v1/auth"
        }
    }


@app.get("/health")
async def health_check():
    """
    Health check endpoint for monitoring.
    """
    return {
        "status": "healthy",
        "service": "ghostcity-alert-api",
        "database": "connected"
    }


@app.exception_handler(404)
async def not_found_handler(request, exc):
    """Custom 404 error handler."""
    return JSONResponse(
        status_code=404,
        content={
            "error": "Not Found",
            "detail": "The requested resource was not found",
            "path": str(request.url)
        }
    )


@app.exception_handler(500)
async def internal_error_handler(request, exc):
    """Custom 500 error handler."""
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "detail": "An unexpected error occurred",
            "message": "Please contact support if this persists"
        }
    )


if __name__ == "__main__":
    import uvicorn
    
    # Run the application
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
