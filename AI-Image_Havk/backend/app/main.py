from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import routes

app = FastAPI(
    title="AI-Driven Image-to-Item Master Data Tool",
    description="API for extracting Item Master Database attributes from product images",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(routes.router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to the AI-Driven Image-to-Item Master Data Tool API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}