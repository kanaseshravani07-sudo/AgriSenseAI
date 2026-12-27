import logging

from fastapi import APIRouter, HTTPException

from schemas.crop_schema import CropInput, LocationCropInput
from services.crop_service import predict_general_crop, predict_location_crop

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/general")
def general_crop_prediction(data: CropInput):
    try:
        return predict_general_crop(data)
    except Exception:
        logger.exception("General crop prediction failed")
        raise HTTPException(
            status_code=500,
            detail="Crop prediction failed. Please try again later."
        )


@router.post("/location-aware")
def location_crop_prediction(data: LocationCropInput):
    try:
        return predict_location_crop(data)
    except Exception:
        logger.exception("Location-aware crop prediction failed")
        raise HTTPException(
            status_code=500,
            detail="Location-aware crop prediction failed. Please try again later."
        )
