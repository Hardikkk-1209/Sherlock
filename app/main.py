"""
Sherlock AI Backend - Main FastAPI Application
AI-Powered Digital Evidence & Investigation Automation Platform
"""

import sys
from pathlib import Path

from fastapi import FastAPI, status
from fastapi.responses import JSONResponse

from app.config.settings import settings
from app.middleware.cors import setup_cors
from app.routes import cases
from app.schemas.case_schema import HealthCheckResponseSchema

# Initialize FastAPI application
app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION,
    docs_url="/api/docs",
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json",
)

# Setup CORS middleware
setup_cors(app)


# ============================================================================
# Health Check Endpoints
# ============================================================================


@app.get(
    "/health",
    response_model=HealthCheckResponseSchema,
    tags=["health"],
    summary="Health Check",
    description="Check if the API is running",
)
async def health_check():
    """
    Health check endpoint to verify the API is running.

    **Returns:**
    - status: "healthy" if running
    - message: Status message
    - version: API version
    """
    return HealthCheckResponseSchema(
        status="healthy",
        message="Sherlock AI API is running",
        version=settings.API_VERSION,
    )


@app.get(
    "/",
    tags=["root"],
    summary="Root Endpoint",
    description="API information",
)
async def root():
    """
    Root endpoint providing API information.

    **Returns:**
    - API name, version, and documentation URLs
    """
    return {
        "name": settings.API_TITLE,
        "version": settings.API_VERSION,
        "description": settings.API_DESCRIPTION,
        "docs": "/api/docs",
        "redoc": "/api/redoc",
        "status": "running",
    }


# ============================================================================
# API Routes
# ============================================================================

# Include case routes
app.include_router(cases.router, prefix=settings.API_PREFIX)


# ============================================================================
# Global Exception Handlers
# ============================================================================


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """
    Global exception handler for unhandled errors

    Returns a structured error response
    """
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "Internal Server Error",
            "detail": str(exc),
            "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR,
        },
    )


@app.exception_handler(ValueError)
async def value_error_handler(request, exc):
    """Handle ValueError exceptions"""
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "error": "Bad Request",
            "detail": str(exc),
            "status_code": status.HTTP_400_BAD_REQUEST,
        },
    )


# ============================================================================
# Startup and Shutdown Events
# ============================================================================


@app.on_event("startup")
async def startup_event():
    """Run on application startup"""
    print(f"[OK] {settings.API_TITLE} v{settings.API_VERSION} starting...")
    print(f"[OK] Environment: {settings.ENVIRONMENT}")
    print(f"[OK] API Prefix: {settings.API_PREFIX}")
    print(f"[OK] Documentation available at /api/docs")


@app.on_event("shutdown")
async def shutdown_event():
    """Run on application shutdown"""
    print(f"[OK] {settings.API_TITLE} shutting down...")


# ============================================================================
# API Information Endpoint
# ============================================================================


@app.get("/api/info", tags=["info"])
async def api_info():
    """Get detailed API information"""
    return {
        "name": settings.API_TITLE,
        "version": settings.API_VERSION,
        "description": settings.API_DESCRIPTION,
        "environment": settings.ENVIRONMENT,
        "api_prefix": settings.API_PREFIX,
        "endpoints": {
            "health": "/health",
            "docs": "/api/docs",
            "redoc": "/api/redoc",
            "cases": f"{settings.API_PREFIX}/cases",
        },
    }