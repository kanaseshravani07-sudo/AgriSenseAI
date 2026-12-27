import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.soil import router as soil_router
from api.crop import router as crop_router


def get_allowed_origins():
    configured_origins = os.getenv(
        "FRONTEND_URL",
        "http://localhost:5173,http://127.0.0.1:5173,http://localhost:4173,http://127.0.0.1:4173"
    )

    return [
        origin.strip().rstrip("/")
        for origin in configured_origins.split(",")
        if origin.strip()
    ]


app = FastAPI(
    title="AgriSenseAI API",
    description="Soil Type Prediction and Crop Recommendation API",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=get_allowed_origins(),
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

app.include_router(
    soil_router,
    prefix="/predict",
    tags=["Soil Prediction"]
)

app.include_router(
    crop_router,
    prefix="/predict",
    tags=["Crop Recommendation"]
)


@app.get("/")
def home():
    return {
        "message": "AgriSenseAI API is running!",
        "services": {
            "soil_prediction": "/predict/soil-type",
            "soil_quality": "/predict/soil-quality",
            "general_crop": "/predict/general",
            "location_aware_crop": "/predict/location-aware",
            "health": "/health",
            "docs": "/docs"
        }
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "message": "AgriSenseAI API is running"
    }
