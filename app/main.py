"""RandaVerify Self-Hosted Portal — main application entry point.

This server is a thin proxy in front of RandaVerify's hosted backend
(api.randaverify.com). It exposes a stable /api/* surface to the
customer's frontend, holds per-request Bearer tokens, and forwards
calls upstream. No NIN, wallet, or user data is stored locally.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import settings
from .routes import auth, nin, wallet

app = FastAPI(
    title="RandaVerify Self-Hosted Portal",
    description="Self-hosted proxy in front of api.randaverify.com",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(wallet.router)
app.include_router(nin.router)


@app.get("/")
async def root():
    return {
        "name": "RandaVerify Self-Hosted Portal",
        "version": "2.0.0",
        "upstream": settings.randaverify_api_base_url,
        "documentation": "/docs",
        "status": "operational",
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "randaveri-portal"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.api_host,
        port=settings.api_port,
        reload=settings.debug,
    )
