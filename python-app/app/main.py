from fastapi import FastAPI

app = FastAPI(
    title="Python FastAPI Docker Demo",
    description="A simple FastAPI application containerized with a multi-stage Dockerfile.",
    version="1.0.0",
)

@app.get("/")
def home():
    return {
        "application": "Python FastAPI",
        "message": "Hello from the Python Docker container!",
        "status": "running",
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
