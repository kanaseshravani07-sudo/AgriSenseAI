import logging

from fastapi import APIRouter, HTTPException

from schemas.soil_schema import SoilInput, SoilQualityInput
from services.soil_service import predict_soil, predict_soil_quality

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/soil-type")
def predict_soil_type(data: SoilInput):
    try:
        return predict_soil(data)
    except Exception:
        logger.exception("Soil type prediction failed")
        raise HTTPException(
            status_code=500,
            detail="Soil type prediction failed. Please try again later."
        )


@router.post("/soil-quality")
def predict_soil_quality_endpoint(data: SoilQualityInput):
    try:
        return predict_soil_quality(data)
    except Exception:
        logger.exception("Soil quality prediction failed")
        raise HTTPException(
            status_code=500,
            detail="Soil quality prediction failed. Please try again later."
        )
