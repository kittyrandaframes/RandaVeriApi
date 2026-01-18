"""
RandaFrame API - Main Application Entry Point
An independent bridge API for NIN Validation services
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .routes import auth, wallet, nin

# Initialize FastAPI app
app = FastAPI(
    title="RandaFrame API",
    description="Independent Bridge API for NIN Validation Services",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router)
app.include_router(wallet.router)
app.include_router(nin.router)


@app.get("/")
async def root():
    """Root endpoint - API information"""
    return {
        "name": "RandaFrame API",
        "version": "1.0.0",
        "description": "Independent Bridge API for NIN Validation Services",
        "documentation": "/docs",
        "status": "operational"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "RandaFrame API"
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug
    )
