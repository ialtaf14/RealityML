from fastapi import FastAPI
from app.api import router

app = FastAPI(
    title="NovaReality API",
    description="Backend for NovaReality - A Business-First AI Assessment & Feasibility Suite",
    version="1.0.0"
)

# Include API routers
from app.api.router import router as api_router
app.include_router(api_router, prefix="/api")

@app.get("/")
def root():
    return {"message": "NovaReality Backend is running. 'Business Reality' is our priority."}
