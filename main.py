from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import accounts, metrics
from app.config import settings

app = FastAPI(
    title="Trellus API Backend",
    description="FastAPI backend wrapper for Trellus analytics platform",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(accounts.router, prefix="/api/v1", tags=["accounts"])
app.include_router(metrics.router, prefix="/api/v1", tags=["metrics"])

@app.get("/")
async def root():
    return {"message": "Trellus API Backend is running", "version": "1.0.0"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
