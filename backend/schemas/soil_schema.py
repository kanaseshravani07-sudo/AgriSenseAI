from pydantic import BaseModel, ConfigDict, Field


class SoilBaseModel(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)


class SoilInput(SoilBaseModel):
    nitrogen: float = Field(..., ge=0, le=200, allow_inf_nan=False)
    phosphorus: float = Field(..., ge=0, le=100, allow_inf_nan=False)
    potassium: float = Field(..., ge=0, le=200, allow_inf_nan=False)
    temperature: float = Field(..., ge=10, le=45, allow_inf_nan=False)
    humidity: float = Field(..., ge=0, le=100, allow_inf_nan=False)
    ph_value: float = Field(..., ge=0, le=14, allow_inf_nan=False)
    rainfall: float = Field(..., ge=0, le=3000, allow_inf_nan=False)
    crop: str = Field(..., min_length=1)


class SoilQualityInput(SoilBaseModel):
    nitrogen: float = Field(..., ge=0, le=200, allow_inf_nan=False)
    phosphorus: float = Field(..., ge=0, le=100, allow_inf_nan=False)
    potassium: float = Field(..., ge=0, le=200, allow_inf_nan=False)
    ph_value: float = Field(..., ge=0, le=14, allow_inf_nan=False)
    soil_moisture: float = Field(..., ge=0, le=100, allow_inf_nan=False)
    organic_carbon: float = Field(..., ge=0, le=20, allow_inf_nan=False)
    electrical_conductivity: float = Field(..., ge=0, le=20, allow_inf_nan=False)
    temperature: float = Field(..., ge=10, le=45, allow_inf_nan=False)
    humidity: float = Field(..., ge=0, le=100, allow_inf_nan=False)
    rainfall: float = Field(..., ge=0, le=3000, allow_inf_nan=False)
