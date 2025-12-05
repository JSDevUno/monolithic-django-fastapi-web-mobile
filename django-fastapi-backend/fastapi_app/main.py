"""
FastAPI Main Application

Modern, high-performance API endpoints using FastAPI.
Integrated with Django via ASGI (see config/asgi.py).
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse
import os

# Import routers
from fastapi_app.routers import auth, users, admin, websocket

# ============================================================================
# FastAPI App Init
# ============================================================================

app = FastAPI(
    title=os.getenv('FASTAPI_TITLE', 'Django FastAPI Backend'),
    description=os.getenv('FASTAPI_DESCRIPTION', 'Production-ready hybrid backend'),
    version=os.getenv('FASTAPI_VERSION', '1.0.0'),
    docs_url=os.getenv('FASTAPI_DOCS_URL', '/docs'),
    redoc_url=os.getenv('FASTAPI_REDOC_URL', '/redoc'),
    openapi_url=os.getenv('FASTAPI_OPENAPI_URL', '/openapi.json'),
)

# ============================================================================
# CORS Middleware
# ============================================================================

CORS_ORIGINS = os.getenv(
    'CORS_ALLOWED_ORIGINS',
    'http://localhost:3000,http://localhost:8080'
).split(',')

app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================================
# Compression Middleware
# ============================================================================

app.add_middleware(GZipMiddleware, minimum_size=1000)

# ============================================================================
# Include Routers
# ============================================================================

app.include_router(auth.router, prefix="/api/v1/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/api/v1/users", tags=["Users"])
app.include_router(admin.router, prefix="/api/v1/admin", tags=["Admin"])
app.include_router(websocket.router, tags=["WebSocket"])

# ============================================================================
# Root Endpoint
# ============================================================================

@app.get("/")
async def root():
    """API root endpoint."""
    return {
        "message": "Django + FastAPI Backend API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }

# ============================================================================
# Health Check
# ============================================================================

@app.get("/api/v1/health")
async def health_check():
    """FastAPI health check endpoint."""
    return {"status": "healthy", "service": "FastAPI"}

# ============================================================================
# Exception Handlers
# ============================================================================

@app.exception_handler(404)
async def not_found_handler(request, exc):
    """Handle 404 errors."""
    return JSONResponse(
        status_code=404,
        content={
            "error": True,
            "message": "Not found",
            "details": {"path": str(request.url)}
        }
    )

@app.exception_handler(500)
async def internal_error_handler(request, exc):
    """Handle 500 errors."""
    return JSONResponse(
        status_code=500,
        content={
            "error": True,
            "message": "Internal server error",
            "details": {"error": str(exc)}
        }
    )
