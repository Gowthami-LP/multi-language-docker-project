"""
Main module for the Python FastAPI application.
"""

from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="Python FastAPI Docker Demo",
    description="A simple FastAPI application.",
    version="1.0.0",
)


@app.get("/")
def get_home():
    """Return the application welcome message and status."""
    try:
        return {
            "application": "Python FastAPI",
            "message": "Hello from the Python Docker container!",
            "status": "running",
        }
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error)) from error


@app.get("/health")
def check_health():
    """Check and return the application health status."""
    try:
        return {"status": "healthy"}
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error)) from error