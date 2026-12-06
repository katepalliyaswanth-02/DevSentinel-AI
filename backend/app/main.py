import os

from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import initialize_database

# Import all API routers
from app.routes.analysis import router as analysis_router
from app.routes.repositories import router as repository_router
from app.routes.scanner import router as scanner_router
from app.routes.test_generator import router as test_generator_router
from app.routes.pipelines import router as pipeline_router
from app.routes.deployment import router as deployment_router
from app.routes.documentation import router as documentation_router
from app.routes.assistant import router as assistant_router

from app.routes.auth import (
    router as auth_router,
    get_current_user
)


# ==========================================
# APPLICATION LIFESPAN
# ==========================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    initialize_database()

    yield


# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="DevSentinel AI",
    description=(
        "Intelligent Code Review and "
        "DevOps Automation Platform"
    ),
    version="1.0.0",
    lifespan=lifespan
)


# ==========================================
# CORS CONFIGURATION
# ==========================================

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173"
]

frontend_url = os.getenv("FRONTEND_URL")

if frontend_url:

    origins.append(
        frontend_url.strip().rstrip("/")
    )


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# ==========================================
# AUTHENTICATION ROUTES
# ==========================================

app.include_router(auth_router)


# ==========================================
# JWT PROTECTED API ROUTES
# ==========================================

protected = [
    Depends(get_current_user)
]


# Code Review
app.include_router(
    analysis_router,
    dependencies=protected
)


# GitHub Repository Integration
app.include_router(
    repository_router,
    dependencies=protected
)


# Bug Detection and Security Scanner
app.include_router(
    scanner_router,
    dependencies=protected
)


# Automatic Test Case Generator
app.include_router(
    test_generator_router,
    dependencies=protected
)


# CI/CD Pipeline Monitoring
app.include_router(
    pipeline_router,
    dependencies=protected
)


# Deployment Failure Analyzer
app.include_router(
    deployment_router,
    dependencies=protected
)


# Documentation Generator
app.include_router(
    documentation_router,
    dependencies=protected
)


# Developer Assistant
app.include_router(
    assistant_router,
    dependencies=protected
)


# ==========================================
# ROOT ENDPOINT
# ==========================================

@app.get("/")
def root():

    return {
        "application": "DevSentinel AI",
        "version": "1.0.0",
        "status": "running",
        "message": "Welcome to DevSentinel AI"
    }


# ==========================================
# HEALTH CHECK
# ==========================================

@app.get("/api/health")
def health_check():

    return {
        "status": "healthy",
        "service": "DevSentinel AI Backend"
    }


# ==========================================
# APPLICATION FEATURES
# ==========================================

@app.get("/api/features")
def features():

    return {
        "application": "DevSentinel AI",
        "version": "1.0.0",
        "features": [
            "User Registration",
            "User Login",
            "JWT Authentication",
            "GitHub Integration",
            "Code Review",
            "Bug Detection",
            "Security Scanner",
            "Test Case Generator",
            "CI/CD Monitoring",
            "Deployment Failure Analysis",
            "Documentation Generator",
            "Developer Assistant"
        ]
    }