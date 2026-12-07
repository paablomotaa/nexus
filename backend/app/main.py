from fastapi import FastAPI

app = FastAPI(
    title="NEXUS API",
    description="Backend API for the NEXUS worldbuilding platform",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {
        "application": "NEXUS",
        "message": "Welcome to the NEXUS API",
        "status": "online",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "nexus-backend",
    }
