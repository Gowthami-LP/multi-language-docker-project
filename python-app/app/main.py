"""
Main module for the Python FastAPI application.

This module initializes the FastAPI application and defines
the home and health-check endpoints.
"""

from fastapi import FastAPI

app = FastAPI(
    title="Python FastAPI Docker Demo",
    description="A simple FastAPI application containerized with a multi-stage Dockerfile.",
    version="1.0.0",
)


@app.get("/")
def home():
    """Return the application welcome message and running status."""
    return {
        "application": "Python FastAPI",
        "message": "Hello from the Python Docker container!",
        "status": "running",
    }


@app.get("/health")
def health():
    """Return the application health status."""
    return {"status": "healthy"}